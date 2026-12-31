"""台本と区切り表から、台本順に番号を振った画像の検索リスト(Google画像検索ボタン付き)をHTML1ファイルで作る。

使い方:
    python -m material_collector.html_sheet 台本.txt 区切り表.txt --title 西崎義展
    (出力は「西崎義展_image_list.html」)
"""

from __future__ import annotations

import argparse
import hashlib
import base64
import json
import re
import subprocess
import unicodedata
from pathlib import Path

from .preset_keywords import parse_keyword_items
from .viewer import SPEAKER_PATTERN
from .zukai import overlay_text, parse_overlay

TEMPLATE_PATH = Path(__file__).with_name("html_sheet_template.html")
START_PATTERN = re.compile(r"^\s*(\d+)\s*[:：]\s*(.*)$")



CAPTION_POSITION = re.compile(r"\s*位置\s*=\s*(-?\d+(?:\.\d+)?)\s*[,、，:：]\s*(-?\d+(?:\.\d+)?)\s*$")


def split_caption_position(caption: str) -> tuple[str, list[float] | None]:
    """「|名前 位置=横%,縦%」の位置を分ける。

    何人か写っている写真で、名前のテロップをその人の所(写真の左上を0,0、右下を100,100 とした割合。
    テロップの下の端の真ん中)に置くため。位置がなければ、これまでどおり画面の下に置く。
    """
    match = CAPTION_POSITION.search(caption)
    if not match:
        return caption.strip(), None
    x, y = (max(0.0, min(100.0, float(v))) for v in match.groups())
    return caption[:match.start()].strip(), [x, y]



# 区切り表にこのメモの行があると、名前のテロップを毎回出す(人物の生涯解説ではない、写真だけの回のため)
CAPTION_EVERY_TIME = re.compile(r"(?m)^\s*#\s*名前テロップ\s*[:：]\s*毎回")


def caption_names(caption: str) -> list[str]:
    """名前のテロップを人ごとに分ける(「小林誠と益川敏英」「山田康雄・納谷悟朗」→ 2人。「ジーン・ケリー」は1人)。"""
    names = []
    for chunk in re.split(r"[、，,＆&]|(?<=[ァ-ヶー一-龥々])と(?=[ァ-ヶ一-龥])", caption):
        parts = [p.strip() for p in chunk.split("・") if p.strip()]
        names += [chunk.strip()] if any(re.fullmatch(r"[ァ-ヴー]+", p) for p in parts) else parts
    return [n for n in names if n]


def captions_first_time_only(images: list[dict]) -> None:
    """名前のテロップを、その人の写真が初めて出る所だけに残す(ユーザーの希望。2026年12月27日
    「人物解説の時名前を入れるようにしてるけど初めの１回だけでいい」)。

    消した名前は capSeen に残す(画面で「区切り表をコピー」したときに、区切り表の「|名前」がなくならないように)。
    """
    seen: set[str] = set()
    for img in images:
        keys = {n: re.sub(r"\s+", "", n) for n in caption_names(img["caption"])}
        if not keys:
            continue
        new = [n for n, key in keys.items() if key not in seen]
        seen.update(keys.values())
        if len(new) < len(keys):
            img["capSeen"] = img["caption"]
            img["caption"] = "、".join(new)


def script_utterances(script_text: str) -> tuple[list[str], list[int]]:
    """台本をセリフ単位にまとめる。

    戻り値: (セリフの本文のリスト, 空行を除いた行番号 → セリフ番号 の対応表)
    「」の中で改行しているセリフは1つにまとめ、続きの行は直前のセリフに属するものとして扱う。
    """
    utterances: list[str] = []
    line_to_utterance: list[int] = []
    open_quote = False
    for raw in script_text.splitlines():
        line = raw.strip()
        if not line:
            continue
        match = SPEAKER_PATTERN.match(line)
        starts = re.match(r"^[^「」\s]{1,10}「", line)
        if match:
            utterances.append(match.group("line"))
            open_quote = False
        elif starts and not open_quote:
            utterances.append(line[starts.end():])
            open_quote = "」" not in line
        elif utterances:
            utterances[-1] += line.rstrip("」")
            if line.endswith("」"):
                open_quote = False
        else:
            utterances.append(line)
        line_to_utterance.append(len(utterances) - 1)
    return utterances, line_to_utterance


def normalize(text: str) -> str:
    """突き合わせ用に、文字と数字だけにする(全角・半角もそろえる)。"""
    return re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", text or ""))


def parse_scene_table(text: str) -> list[dict]:
    """区切り表を読む。「## 見出し」と「開始行: 日本語=English, ...」の並び。

    同じ時間に並べて出す画像(ユーザーの希望。2026年11月19日「2、3作品出てくる解説の時には並べて同時に出していい。
    1枚の途中で別の重要な本や人が出たら、あいている所に並べておいてもいい」):
      ・「A + B」… AとBを同時に、横に並べて出す
      ・「+243: C」… 前の区切りの画像を出したまま、243行目からCを横の空いている所に足す
    「,」で区切ったものは、これまでどおり区切りのセリフを等分して順に出す。
    「~行: 種類 …」は、区切りの画像の上に、その行から重ねて出す図解(イラスト・文字・矢印など。zukai.py を参照)。
    図解の「絵」は検索して貼る画像なので、ふつうの画像と同じ通し番号が付く(keywords に入り、overlays の同じ位置に図解の指定が入る)。
    """
    segments: list[dict] = []
    topic = ""
    order = 0
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("##"):
            topic = line.lstrip("#").strip()
            continue
        if line.startswith("#"):
            continue
        if line[:1] in "~～〜":
            match = START_PATTERN.match(line[1:].strip())
            if not match:
                raise ValueError(f"区切り表の書式が読めません: {raw.strip()!r}")
            if not segments:
                raise ValueError(f"「~」の行の前に、ふつうの区切りの行が要ります: {raw.strip()!r}")
            seg = segments[-1]
            at = int(match.group(1))
            if at < seg["start"]:
                raise ValueError(f"「~{at}:」は、前の区切り({seg['start']}行目から)より前の行です。")
            spec = parse_overlay(at, match.group(2))
            order += 1
            spec["ord"] = order
            if spec["kind"] == "絵":
                words, _, caption = spec.pop("words").partition("|")
                parsed = parse_keyword_items(words.replace(",", " ").replace("、", " "))
                seg["keywords"].append(parsed[0])
                seg["captions"].append(caption.strip())
                seg["triggers"].append(spec["trigger"].split("/") if spec["trigger"] else None)
                seg["joins"].append(False)
                seg["ats"].append(None)
                seg["overlay"].append(spec)
            else:
                seg["shapes"].append(spec)
            continue
        join_line = line[:1] in "+＋"
        if join_line:
            line = line[1:].strip()
        match = START_PATTERN.match(line)
        if not match:
            raise ValueError(f"区切り表の書式が読めません: {raw.strip()!r}")
        start = int(match.group(1))
        # 「検索ワード=英語|名前 @きっかけ」の「|」の後ろは、人の写真に入れる名前のテロップ。
        # 「@」の後ろは、この画像を出すきっかけになる台本の言葉(区切りの見直し用。「/」で複数。HTMLには使わない)
        keywords, captions, triggers, joins, ats = [], [], [], [], []
        # 「|名前 位置=25,70」のカンマは画像の区切りではないので、先に「:」にしておく
        body = re.sub(r"(位置\s*=\s*-?[\d.]+)\s*[,、，]\s*(?=-?\d)", r"\1:", match.group(2))
        for item in re.split(r"[,、，]", body):
            for j, part in enumerate(re.split(r"\s*[+＋]\s*", item)):
                part, at, trigger = part.partition("@")
                words, _, caption = part.partition("|")
                parsed = parse_keyword_items(words)
                if parsed:
                    keywords.append(parsed[0])
                    captions.append(caption.strip())
                    triggers.append([t.strip() for t in trigger.split("/") if t.strip()] if at else None)
                    joins.append(join_line or j > 0)
                    ats.append(start if join_line else None)
        if join_line:
            if not segments:
                raise ValueError(f"「+」の行の前に、ふつうの区切りの行が要ります: {raw.strip()!r}")
            seg = segments[-1]
            if start < seg["start"]:
                raise ValueError(f"「+{start}:」は、前の区切り({seg['start']}行目から)より前の行です。")
            for key, values in (("keywords", keywords), ("captions", captions), ("triggers", triggers), ("joins", joins), ("ats", ats)):
                seg[key].extend(values)
            seg["overlay"].extend([None] * len(keywords))
            continue
        segments.append(
            {"topic": topic, "start": start, "keywords": keywords, "captions": captions, "triggers": triggers, "joins": joins, "ats": ats,
             "overlay": [None] * len(keywords), "shapes": []}
        )
    starts = [s["start"] for s in segments]
    if starts != sorted(set(starts)):
        raise ValueError("区切り表の開始行は、小さい順に重複なく並べてください。")
    for i, seg in enumerate(segments):
        end = segments[i + 1]["start"] - 1 if i + 1 < len(segments) else None
        for at in seg["ats"]:
            if at is not None and end is not None and at > end:
                raise ValueError(f"「+{at}:」は、{seg['start']}行目からの区切り({end}行目まで)の外です。次の区切りの行として書いてください。")
        for spec in [o for o in seg["overlay"] if o] + seg["shapes"]:
            if end is not None and spec["at"] > end:
                raise ValueError(f"「~{spec['at']}:」は、{seg['start']}行目からの区切り({end}行目まで)の外です。")
            if end is not None and spec.get("reveal") and spec["reveal"] > end:
                raise ValueError(f"「~{spec['at']}:」の「開く={spec['reveal']}」は、{seg['start']}行目からの区切り({end}行目まで)の外です。")
        if all(seg["overlay"]) and seg["keywords"]:
            raise ValueError(f"{seg['start']}行目からの区切りに、下に敷く画像(写真や「図解の背景 古紙」)がありません。")
    return segments


def image_groups(segment: dict) -> list[list[int]]:
    """区切りの画像を、同時に並べて出すまとまりに分ける(番号は segment の keywords の位置)。図解の「絵」は入れない。"""
    groups: list[list[int]] = []
    overlay = segment.get("overlay") or [None] * len(segment["keywords"])
    for k, joined in enumerate(segment.get("joins") or [False] * len(segment["keywords"])):
        if overlay[k]:
            continue
        if joined and groups:
            groups[-1].append(k)
        else:
            groups.append([k])
    return groups


def script_lines(script_text: str) -> list[dict]:
    lines = []
    for raw in script_text.splitlines():
        raw = raw.strip()
        if not raw:
            continue
        match = SPEAKER_PATTERN.match(raw)
        if match:
            lines.append({"speaker": match.group("speaker"), "text": match.group("line")})
        else:
            lines.append({"speaker": "", "text": raw})
    return lines


def parse_yomi_table(text: str) -> dict[int, str]:
    """読みの直し表を読む。「開始行: よみ」の並び(「#」で始まる行はメモ)。"""
    readings: dict[int, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = START_PATTERN.match(line)
        if not match or not match.group(2).strip():
            raise ValueError(f"読みの直し表の書式が読めません: {line!r}")
        readings[int(match.group(1))] = to_aquestalk_kana(match.group(2).strip())
    return readings


# ゆっくりボイス(AquesTalk)の読みには「づ」「ぢ」が使えず、入っているとそのセリフの声が作られない。
# YMM4自身も「ねばりずよい」のように「ず」「じ」で書くので、それに合わせる
_AQUESTALK_KANA = str.maketrans({"づ": "ず", "ぢ": "じ", "ヅ": "ず", "ヂ": "じ"})


# 「ゔ」も読めず、そのセリフの声が作られない(2026年11月23日、TAIJIの「へゔぃめたる」の3セリフで声が出なかった)。
# 日本語で言うときの音(ヘビーメタル)に合わせて、ば行にする
_VU = {"ゔぁ": "ば", "ゔぃ": "び", "ゔぇ": "べ", "ゔぉ": "ぼ", "ゔゅ": "びゅ", "ゔ": "ぶ"}


def to_aquestalk_kana(reading: str) -> str:
    reading = reading.translate(_AQUESTALK_KANA).replace("ヴ", "ゔ")
    small = str.maketrans("ァィェォュ", "ぁぃぇぉゅ")
    return re.sub("ゔ[ぁぃぇぉゅァィェォュ]?", lambda m: _VU[m.group(0).translate(small)], reading)


def page_ids(title: str, script_text: str, table_text: str) -> list[str]:
    """貼った画像をブラウザに覚えておくときの、画像リストの名前(ID)。今の作り方と、前の作り方の2つを返す。
    同じ人物でも台本や区切りが違えば別のものとして扱う。名前のテロップ「|名前」・きっかけ「@〜」・「#」のメモは、
    あとから足したり直したりしても貼った画像が消えないように数えない。"""
    new_table = re.sub(r"\s*[|@][^,、，\n]*", "", re.sub(r"(?m)^\s*#(?!#).*\n?", "", table_text))
    # 2026-11-14 までの作り方(「|名前」と、名前テロップの説明のメモだけを数えなかった)
    old_table = re.sub(r"\|[^,、，\n]*", "", re.sub(r"(?m)^# 人の写真には.*\n", "", table_text))
    ids = []
    for table in (new_table, old_table):
        page_id = hashlib.sha1((title + "\n" + script_text + "\n" + table).encode("utf-8")).hexdigest()[:12]
        if page_id not in ids:
            ids.append(page_id)
    return ids


def previous_versions(title: str, versions: list[tuple[str, str]], current_id: str) -> list[dict]:
    """前の版の画像リストで貼った画像を引き継ぐための、前の版のIDと「番号・検索ワード・開始行」の一覧(新しい版から順)。"""
    result, seen = [], {current_id}
    for script_text, table_text in versions:
        try:
            segments = parse_scene_table(table_text)
        except ValueError:
            continue
        images, number = [], 0
        for segment in segments:
            for keyword in segment["keywords"]:
                number += 1
                images.append({"no": number, "ja": keyword.ja, "start": segment["start"]})
        for page_id in page_ids(title, script_text, table_text):
            if page_id not in seen:
                seen.add(page_id)
                result.append({"id": page_id, "images": images})
    return result


def build_sheet(
    script_text: str,
    table_text: str,
    title: str,
    yomi_text: str | None = None,
    previous: list[tuple[str, str]] | None = None,
    preload: dict[int, str] | None = None,
) -> str:
    lines = script_lines(script_text)
    utterances, line_to_utterance = script_utterances(script_text)
    segments = parse_scene_table(table_text)
    if not segments or segments[0]["start"] != 1:
        raise ValueError("区切り表の最初の開始行は 1 にしてください。")
    if segments[-1]["start"] > len(lines):
        raise ValueError(f"開始行 {segments[-1]['start']} が台本の行数({len(lines)}行)を超えています。")
    number = 0
    for i, segment in enumerate(segments):
        end = segments[i + 1]["start"] - 1 if i + 1 < len(segments) else len(lines)
        segment["end"] = end
        segment["lines"] = lines[segment["start"] - 1 : end]
        segment["u"] = line_to_utterance[segment["start"] - 1]  # 区切りの最初のセリフの番号(YMM4に並べるとき使う)
        if not segment["keywords"]:
            raise ValueError(f"{segment['start']}行目からの区切りに画像がありません。どの区切りにも1枚以上入れてください。")
        images = []
        captions = segment.pop("captions")
        triggers = segment.pop("triggers")
        joins = segment.pop("joins")
        ats = segment.pop("ats")
        overlay = segment.pop("overlay")
        for keyword, caption, trigger, joined, at, ov in zip(segment.pop("keywords"), captions, triggers, joins, ats, overlay):
            number += 1
            # 「日本語=英語=母語」の3つ目は母語の検索ワード
            en, _, native = keyword.en.partition("=")
            caption, cap_pos = split_caption_position(caption)
            images.append({"no": number, "ja": keyword.ja, "en": en.strip() or keyword.ja, "native": native.strip(), "caption": caption})
            if cap_pos:
                images[-1]["capPos"] = cap_pos
            if ov:
                # 図解の「絵」: 区切りの画像の上に、ov["at"] 行目から重ねて出す
                images[-1]["ov"] = {k: v for k, v in ov.items() if k != "trigger"}
                if ov["at"] > end:
                    raise ValueError(f"「~{ov['at']}:」は、{segment['start']}行目からの区切り({end}行目まで)の外です。")
            if joined:
                # 前の画像と同時に、横に並べて出す。at はその画像を出し始める行(なければ前の画像と同時)
                images[-1]["with"] = True
                if at is not None:
                    images[-1]["at"] = at
                    images[-1]["atU"] = line_to_utterance[at - 1]
            if trigger is not None:
                # 区切り表の「@きっかけ」。画面で区切りを編集して「区切り表をコピー」したときに残す
                images[-1]["trigger"] = "/".join(trigger) or "-"
        segment["images"] = images

    wide = any(seg.get("shapes") or any("ov" in img for img in seg["images"]) for seg in segments)
    if not wide and not CAPTION_EVERY_TIME.search(table_text):
        captions_first_time_only([img for seg in segments for img in seg["images"]])

    # YMM4のセリフと台本のセリフを、本文で突き合わせるための一覧
    # 貼った画像やチェックはブラウザに保存する(page_ids を参照)
    page_id = page_ids(title, script_text, table_text)[0]
    data = {
        "title": title, "id": page_id, "segments": segments, "utterances": [normalize(u) for u in utterances],
        # 行(空行を除いた番号 - 1)ごとのセリフ番号。画像リストの画面で区切りを動かすときに使う
        "lineU": line_to_utterance,
        # 前の版の画像リストで貼った画像を、検索ワードと位置で引き継ぐ
        "previous": previous_versions(title, [(script_text, table_text)] + list(previous or []), page_id),
    }
    if preload:
        # Claude が選んで最初から入れておく画像(番号 → data URL)。最初に開いたときだけ空いている番号に入る
        data["preload"] = {str(no): url for no, url in preload.items() if 1 <= no <= number}
        # 画像を選び直して作り直したとき、前の版で入れた画像を入れかえるための目印
        data["preloadVersion"] = hashlib.sha1(json.dumps(data["preload"], sort_keys=True).encode()).hexdigest()[:12]
    if yomi_text:
        # YMM4の読み(発音)をセリフごとに直すための読み。キーはセリフの番号
        readings = {}
        for start, reading in parse_yomi_table(yomi_text).items():
            if not 1 <= start <= len(line_to_utterance):
                raise ValueError(f"読みの直し表の開始行 {start} が台本の行数({len(lines)}行)を超えています。")
            u = line_to_utterance[start - 1]
            if start > 1 and line_to_utterance[start - 2] == u:
                raise ValueError(f"読みの直し表の {start} 行目はセリフの途中です。セリフの1行目の番号で書いてください。")
            readings[str(u)] = reading
        data["readings"] = readings
    if wide:
        # 図解の文字の字体(Noto Sans JP Black)。使う文字だけを抜き出して入れる
        data["zkFont"] = font_subset(overlay_text(table_text))
        # 「棒人間 だれ=霊夢」の顔(立ち絵から目と口を消したもの。thumb_faces.py で作る)
        heads = {w: Path(__file__).with_name("thumb_assets") / f"{f}_顔なし.webp" for w, f in (("霊夢", "reimu"), ("魔理沙", "marisa"))}
        data["zkHeads"] = {w: "data:image/webp;base64," + base64.b64encode(p.read_bytes()).decode()
                           for w, p in heads.items() if re.search(rf"だれ[=＝]{w}", table_text)}
        # 人物の生涯解説ではない回なので、画像の枠を横79%に広げる(2026-12-09)
        data["wide"] = True
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    return template.replace("__TITLE__", title).replace("/*__DATA__*/null", payload)


ZUKAI_FONT = Path(__file__).with_name("zukai_assets") / "CorporateLogoBold.ttf"
# 図解の文字に使う字体に、いつも入れておく文字(かな・英数字・記号)
_BASE_CHARS = "".join(chr(c) for c in list(range(0x20, 0x7F)) + list(range(0x3041, 0x3097)) + list(range(0x30A1, 0x30FD)))
_BASE_CHARS += "、。・ー〜！？（）「」『』【】％※→←↑↓…０１２３４５６７８９＋－×÷＝"


def font_subset(text: str) -> str | None:
    """図解の字体から、text に出てくる文字だけを抜き出した字体(data URL)。字体の仕組みがなければ None(ふつうの字体で書く)。"""
    try:
        from fontTools import subset
    except ImportError:
        return None
    if not ZUKAI_FONT.exists():
        return None
    import io

    options = subset.Options()
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    font = subset.load_font(str(ZUKAI_FONT), options)
    sub = subset.Subsetter(options)
    sub.populate(text=text + _BASE_CHARS)
    sub.subset(font)
    out = io.BytesIO()
    font.save(out)
    return "data:font/ttf;base64," + base64.b64encode(out.getvalue()).decode()


def load_images(folder: Path) -> dict[int, str]:
    """「001_ワード.jpg」のような画像を、番号 → data URL にする。"""
    types = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".gif": "image/gif", ".webp": "image/webp"}
    images: dict[int, str] = {}
    for path in sorted(folder.iterdir()):
        m = re.match(r"(\d+)", path.name)
        kind = types.get(path.suffix.lower())
        if m and kind and int(m.group(1)) not in images:
            images[int(m.group(1))] = f"data:{kind};base64," + base64.b64encode(path.read_bytes()).decode()
    return images


def git_history(script: Path, table: Path) -> list[tuple[str, str]]:
    """git にコミットされている前の版の(台本, 区切り表)を、新しい順に返す。git がなければ空。"""
    def git(*args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=table.resolve().parent, capture_output=True, text=True, encoding="utf-8", check=True
        ).stdout

    try:
        commits = git("log", "--format=%H", "--", table.name).split()
        versions = []
        for commit in commits:
            table_text = git("show", f"{commit}:./{table.name}")
            try:
                script_text = subprocess.run(
                    ["git", "show", f"{commit}:./{script.name}"], cwd=script.resolve().parent,
                    capture_output=True, text=True, encoding="utf-8", check=True,
                ).stdout
            except subprocess.CalledProcessError:
                script_text = script.read_text(encoding="utf-8")
            versions.append((script_text, table_text))
        return versions
    except (OSError, subprocess.CalledProcessError):
        return []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="台本と区切り表から、素材確認用のHTMLを作る")
    parser.add_argument("script", type=Path)
    parser.add_argument("table", type=Path)
    parser.add_argument("output", type=Path, nargs="?", help="省略すると「タイトル_image_list.html」")
    parser.add_argument("--title", required=True)
    parser.add_argument("--images", type=Path, help="「001_ワード.jpg」のように番号で始まる画像のフォルダ。最初から画像リストに入れておく")
    parser.add_argument("--yomi", type=Path, help="読みの直し表。省略すると「台本の名前_yomi.txt」があれば使う")
    args = parser.parse_args(argv)
    yomi = args.yomi or args.script.with_name(args.script.stem + "_yomi.txt")
    yomi_text = yomi.read_text(encoding="utf-8") if yomi.exists() else None
    if args.yomi and yomi_text is None:
        parser.error(f"読みの直し表が見つかりません: {args.yomi}")
    previous = git_history(args.script, args.table)
    preload = load_images(args.images) if args.images else None
    html = build_sheet(
        args.script.read_text(encoding="utf-8"), args.table.read_text(encoding="utf-8"), args.title, yomi_text, previous,
        preload,
    )
    if preload:
        print(f"画像を {len(preload)} 枚入れました: {args.images}")
    if previous:
        print(f"前の版の区切り表 {len(previous)} 個から、貼った画像を引き継げるようにしました")
    if yomi_text:
        print(f"読みの直し表を使いました: {yomi}")
    output = args.output or Path(f"{args.title}_image_list.html")
    output.write_text(html, encoding="utf-8")
    print(f"作成しました: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
