"""区切り表の見直し用チェック。画像を切り替えるタイミングが、台本の話とずれていないかを確かめる。

使い方:
    python -m material_collector.check_scenes scripts/台本.txt scripts/台本_scenes.txt

区切り表の各画像には「@きっかけ」を書いておく。その画像を出すきっかけになる、台本の中の言葉:
    57: 関根金次郎=Kinjiro Sekine|関根金次郎 @実力で勝ち取る
    18: いらすとや 熱 子供=irasutoya fever child @腸チフス/熱
  ・「/」で区切ると、どれか1つが出てくればよい
  ・本人の写真で話を続けるときなど、きっかけの言葉がないときは「@-」
このチェックで分かること:
  - きっかけの言葉が、その画像を出しているあいだに出てこない
  - きっかけの言葉が、出し始めの2セリフより後で初めて出てくる(切り替えが早すぎる)
  - きっかけの言葉が、1つ前の画像の最後の2セリフにもう出てくる(切り替えが遅すぎる)
  - 霊夢のセリフから始まっている(あいづち・ツッコミは前の区切りに含める)
  - きっかけの言葉が、出し始めのセリフに出てこない(切り替えが早すぎる。前置きの「ところが」の行ではなく、話が出てくる行から出す)
  - きっかけ(@)が書いていない
  - 名前テロップ(|名前)を付けた人の名前を、その写真が出るまでに誰も言っていない(「誰？」となる)
  - 写真の下の文字(説明)を使っている(写真の画面は名前だけにする)
  - 図解の回で、後ろの画像の区切りが多すぎる(1つの章に1枚)
  - 図解の回で、同じ並べ方の画面(絵を横に並べて下に名前)が何画面も続く・半分を超えている
  - 図解の文字に、1行で入るのに改行がある
  - 図解の回で、絵のない文字だけの画面が15%を超えている
  (区切りの長さは見ない。話が変わる所なら1セリフで変えてよく、同じ話題なら何セリフ続いてもよい。ユーザーの希望)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import re

from .html_sheet import image_groups, parse_scene_table, script_utterances, split_caption_position
from .wrap_script import ending_note, opening_note, reimu_note, rough_note

REIMU = "霊夢"
HEAD = 2  # 出し始めの何セリフ以内に、きっかけの言葉が出てくればよいか


def _script_rows(script_text: str) -> list[dict]:
    """空行を除いた1行ごとに、その行が属するセリフ(話者・全文・何番目のセリフか)を返す。

    「」の中で改行しているセリフ(34文字を超えて折り返したもの)は、続きの行も同じセリフとして扱う。
    """
    utterances, line_to_utterance = script_utterances(script_text)
    speakers: dict[int, str] = {}
    rows = [raw.strip() for raw in script_text.splitlines() if raw.strip()]
    for row, u in zip(rows, line_to_utterance):
        if u not in speakers:
            m = re.match(r"^([^「」\s]{1,10})「", row)
            speakers[u] = m.group(1) if m else ""
    return [
        {"speaker": speakers[u], "text": utterances[u], "utt": u, "head": i == 0 or line_to_utterance[i - 1] != u}
        for i, u in enumerate(line_to_utterance)
    ]


def _first_hit(words: list[str], lines: list[dict], first: int, last: int) -> int | None:
    for number in range(first, last + 1):
        if any(w in lines[number - 1]["text"] for w in words):
            return number
    return None


KIN = re.compile("父|母|両親|夫|妻|兄|弟|姉|妹|祖父|祖母|息子|娘|家族")  # 「アリの両親」のように、誰なのかが名前テロップで分かるもの
KATAKANA = "ァ-ヶー"


def _name_said(name: str, text: str) -> bool:
    """名前(名字だけ・名前だけでもよい)が text に出てくるか。「シングル」の中の「シン」のような、別の言葉の一部は数えない。"""
    if name in text:
        return True
    name = re.sub(r"^ザ・|\d世$", "", name)  # 「ザ・ベンチャーズ」は「ベンチャーズ」、「アレクサンデル6世」は「アレクサンデル」でよい
    if name in text:
        return True
    parts = [p for p in re.split(r"[・＝=]", name) if len(p) >= 2]
    if len(parts) > 1:
        # 「ジョー・フレージャー」の「ジョー」で「ジョー・マーティン」が出たことにならないように、続きの「・」も見る
        return any(re.search(rf"(?<![{KATAKANA}・]){re.escape(p)}(?![{KATAKANA}・＝])", text) for p in parts) or bool(
            re.search(rf"・{re.escape(parts[-1])}(?![{KATAKANA}])", text))
    if re.fullmatch(r"[一-龥々ぁ-んァ-ヶー]{3,}", name) and re.match(r"[一-龥]", name):
        return name[:2] in text or name[-2:] in text  # 名字か名前だけ
    return False


def unnamed_people(caption: str, lines: list[dict], first: int) -> list[tuple[str, int | None]]:
    """写真を出すセリフと次のセリフ(「1人の男と出会う」→「〇〇だ」)までに名前が出てこない人と、名前が初めて出る行。"""
    result = []
    limit = lines[first - 1]["utt"] + HEAD - 1
    for name in re.split(r"[、,＆&\s　]+|(?<=[ァ-ヶー])と(?=[ァ-ヶ])", split_caption_position(caption)[0]):
        if not name or KIN.search(name):
            continue
        hit = next((n for n, line in enumerate(lines, 1) if _name_said(name, line["text"])), None)
        if hit is None or lines[hit - 1]["utt"] > limit:
            result.append((name, hit))
    return result


ONE_LINE = 14  # この字数までの図解の文字は1行で入る


def check(script_text: str, table_text: str, notes: list[str] | None = None) -> list[dict]:
    notes = [] if notes is None else notes
    lines = _script_rows(script_text)
    segments = parse_scene_table(table_text)
    total = len(lines)
    if segments and segments[-1]["start"] > total:
        raise ValueError(f"区切り表の開始行 {segments[-1]['start']} が、台本の行数 {total} を超えています。")
    images = []
    number = 0
    base = 0
    for i, seg in enumerate(segments):
        end = segments[i + 1]["start"] - 1 if i + 1 < len(segments) else total
        span = max(end - seg["start"] + 1, 1)
        groups = image_groups(seg)
        count = len(groups) or 1
        for g, group in enumerate(groups):
            # YMM4に並べるときと同じく、1つの区切りに順に出すまとまりが2つあれば、セリフを等分して順に出す
            g_first, g_last = seg["start"] + span * g // count, seg["start"] + span * (g + 1) // count - 1
            for j, k in enumerate(group):
                number = base + k + 1
                at = seg["ats"][k]
                # 並べて出す画像(「+」)は、その画像を出し始める行から、まとまりの終わりまで
                first = max(at, g_first) if at else g_first
                images.append({
                    "no": number, "topic": seg["topic"], "ja": seg["keywords"][k].ja, "triggers": seg["triggers"][k],
                    "first": first, "last": g_last, "seg_start": g == 0 and j == 0, "joined": j > 0,
                    "caption": seg["captions"][k],
                })
        # 図解(「~行:」)は、きっかけの言葉がその行のセリフに出てくるか見る
        for k, ov in enumerate(seg["overlay"]):
            if ov:
                images.append({
                    "no": base + k + 1, "topic": seg["topic"], "ja": "図解 " + seg["keywords"][k].ja, "triggers": seg["triggers"][k],
                    "first": ov["at"], "last": ov["at"], "seg_start": False, "joined": True, "overlay": True,
                })
        # 図解の文字の、いらない改行と、絵のない画面(ユーザーの希望。2026年12月22日「1行で済む所の不要な改行が多い」「ここ図書いてほしい」)
        for ov in seg["shapes"]:
            text = ov.get("text") or ""
            if ov["kind"] == "説明":  # ユーザーの希望。2026年12月22日「画像だったら下のテキスト切り替わるのなんかやだ」→ 案C
                notes.append(f"{ov['at']}行: 説明「{text}」は使わない(写真の画面は名前だけ。比べ・数字は図解の画面に切り替える)")
            plain = re.sub(r"[［］【】《》\n]", "", text)
            if ov["kind"] == "文字" and "\n" in text and len(plain) <= ONE_LINE:
                notes.append(f"{ov['at']}行: 「{plain}」は{len(plain)}字なので1行で書く(改行をやめる)")
        for ov in seg["shapes"]:
            if ov["kind"] not in ("消す", "薄く", "暗く", "戻す"):
                images.append({
                    "no": "図", "topic": seg["topic"], "ja": "図解 " + ov["src"], "triggers": ov["trigger"].split("/") if ov["trigger"] else ["-"],
                    "first": ov["at"], "last": ov["at"], "seg_start": False, "joined": True, "overlay": True,
                })
        base += len(seg["keywords"])
    images.sort(key=lambda img: (img["first"], 0 if not img.get("overlay") else 1))
    for idx, img in enumerate(images):
        first, last = img["first"], img["last"]
        warnings = []
        if img["seg_start"] and first != 1 and lines[first - 1]["speaker"] == REIMU:
            warnings.append("霊夢のセリフから始まっている → 1つ前の区切りに含める")
        # ユーザーの希望。2026年12月22日「名前が解説に出てないのに出てきたら誰？ってなる」
        for name, hit in unnamed_people(img.get("caption") or "", lines, first):
            warnings.append(
                f"「{name}」の名前がまだ出ていない → " + (f"名前が出る {hit} 行目から出す" if hit else "台本で名前を言うか、主人公・場所・物の写真にする"))
        words = img["triggers"]
        if words is None:
            warnings.append("きっかけ(@)が書いていない")
        elif words and words != ["-"]:
            hit = _first_hit(words, lines, first, last)
            if hit is None:
                later = _first_hit(words, lines, last + 1, total)
                earlier = _first_hit(words, lines, 1, first - 1)
                where = f"(台本では {later} 行目に出てくる)" if later else (f"(台本では {earlier} 行目に出てくる)" if earlier else "(台本のどこにも出てこない)")
                warnings.append(f"きっかけ「{'/'.join(words)}」が、この画像のあいだに出てこない{where}")
            elif lines[hit - 1]["utt"] > lines[first - 1]["utt"]:
                # 画像は、その話が出てくるセリフから出す(「ところがそうじゃなかった。」の次の「1900年、〇〇が発売」から。ユーザーの希望)
                warnings.append(f"きっかけ「{'/'.join(words)}」は {hit} 行目で初めて出てくる → 切り替えが早すぎる(開始行を {lines.index(next(l for l in lines if l['utt'] == lines[hit - 1]['utt'])) + 1} に)")
            prevs = [p for p in images[:idx] if not p.get("overlay")]
            if prevs and img["seg_start"]:
                prev = prevs[-1]
                # 1つ前の画像の最後の2セリフ(出し始めの2セリフは除く)
                last_utt = lines[prev["last"] - 1]["utt"]
                head_utt = lines[prev["first"] - 1]["utt"] + HEAD
                tail_from = next(
                    (r for r in range(prev["first"], prev["last"] + 1) if lines[r - 1]["utt"] >= max(head_utt, last_utt - 1)),
                    prev["last"] + 1,
                )
                early = _first_hit(words, lines, tail_from, prev["last"])
                if early is not None:
                    warnings.append(f"きっかけ「{'/'.join(words)}」は 1つ前の画像の {early} 行目でもう出てくる → 切り替えが遅すぎる(開始行を {early} に)")
        img["lines"] = lines[first - 1 : last]
        img["warnings"] = warnings
    return images


def title_call_note(script_text: str, table_text: str) -> str | None:
    """図解の回で、タイトルコール(「今回は『〜』について解説していくぜ」)のセリフに題の「印」がなければ知らせる

    ユーザーの希望(2026年12月23日): タイトルコールで、題の文字を毎回バンッと出す。
    """
    if not re.search(r"^~\d+:", table_text, re.M):
        return None  # 人物の生涯解説(図解なし)
    rows = [l.strip() for l in script_text.splitlines() if l.strip()]
    starts = [i for i, l in enumerate(rows) if re.match(r"\S{1,6}「", l)]
    for k, i in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(rows)
        if re.search(r"今回は『.+』.*解説", "".join(rows[i:end])):
            marks = {int(n) for n in re.findall(r"^~(\d+):\s*印「(?!第.+?章)", table_text, re.M)}
            if marks & set(range(i + 1, end + 1)):
                # 題のカードは「よろしくお願いします」まで出て、そこで前の画像も終わる。次の区切りはその次のセリフから
                if k + 1 < len(starts) and re.search("よろしく.*お願い", rows[starts[k + 1]]):
                    after = starts[k + 2] + 1 if k + 2 < len(starts) else len(rows) + 1
                    firsts = {int(n) for n in re.findall(r"^(\d+):", table_text, re.M)}
                    if after <= len(rows) and after not in firsts:
                        return f"⚠ 題のカードは「よろしくお願いします」で終わる。次の区切り(下地)を {after}行目 から始める"
                    if any(end < n < after for n in firsts):
                        return f"⚠ 「よろしくお願いします」の行で画像を変えない(題のカードを出し続ける)。次の区切りは {after}行目 から"
                return None
            return f"⚠ タイトルコール({i + 1}行目)に題がない。「~{i + 1}: 印「(題)」 @-」を書く(文字がバンッと出る)"
    return None


def chapter_card_note(table_text: str) -> str | None:
    """章の始まりの紙のカードが残っていれば知らせる(ユーザーの希望。2026年12月25日「第〇章って間に入ってるの無くす」)"""
    lines = re.findall(r"^~(\d+):\s*印「(?:第.+?章|まとめ)", table_text, re.M)
    return f"⚠ 章のカードは使わない。{'・'.join(lines)}行目の「印」を消す" if lines else None


MAX_SCENES = 15  # 後ろの画像の区切りの数(1つの章に1枚)


def scene_count_note(script_text: str, table_text: str) -> str | None:
    """図解の回で、後ろの画像の区切りが多すぎるときに知らせる(画面を全部消す回数は決めない。2026年12月30日)"""
    segments = parse_scene_table(table_text)
    shapes = [ov for seg in segments for ov in seg["shapes"]]
    drawn = sum(ov["kind"] not in ("消す", "薄く", "暗く", "戻す") for ov in shapes) + sum(1 for seg in segments for ov in seg["overlay"] if ov)
    lines = _script_rows(script_text)
    if re.search(r"^~\d+: 絵 ページ ", table_text, re.M):  # 1ページずつ手で組む回は、下地もページごとに変える(2026年12月31日)
        return None
    # 写真1枚の区切りは、話に合わせて何枚はさんでもよい。同じ下地に戻るのも1枚と数える(2026年12月31日)
    backs = {m[1] for m in re.finditer(r"^\d+: 下地 (.+?)=", table_text, re.M)}
    if drawn < 100 or not lines or lines[-1]["utt"] + 1 < 200 or len(backs) <= MAX_SCENES:
        return None
    return f"⚠ 下地が{len(backs)}種類。1つの章に1枚にして、{MAX_SCENES}種類までにする"


SHORT_SCREEN = 6  # この行数より早く丸ごと替わる画面を「短い画面」と数える
SHORT_RUN = 4  # 短い画面がこの数だけ続いたら知らせる


def short_screens_note(table_text: str) -> str | None:
    """図解の回で、画面が丸ごと替わる所が細かく続くときに知らせる

    ユーザーの指摘(2026年12月30日「これコロコロ画が変わってッ疲れない？」)。1画面に図を1つずつにして、約4行に1回替わっていた。
    同じ行に後ろの画像の切り替えと「消す 全部」があれば、1回と数える。
    """
    starts: list[int] = []
    total = 0
    for row in table_text.splitlines():
        m = re.match(r"(~?)(\d+):\s*(.*)", row)
        if not m:
            continue
        total += bool(m[1])
        if (not m[1] or re.match(r"消す(\s+全部)?\s*(@|$)", m[3])) and int(m[2]) not in starts:
            starts.append(int(m[2]))
    if total < 100:
        return None
    notes, run = [], []
    for at, end in zip(starts, starts[1:] + [starts[-1] + 999]):
        if end - at < SHORT_SCREEN:
            run.append(at)
            continue
        if len(run) >= SHORT_RUN:
            notes.append(f"⚠ 短い画面が{len(run)}回続いている({'・'.join(map(str, run))}行)。"
                         "図を出したまま、ラベルや数字を足して1つの画面にまとめる")
        run = []
    return "\n".join(notes) or None


PICS = ("絵", "棒人間", "玉", "円グラフ", "時計", "水そう", "湖")
CHARTS = ("棒", "グラフ", "線", "円グラフ", "時計")


def layout_note(table_text: str) -> str | None:
    """図解の回で、同じ並べ方の画面が続くときに知らせる

    ユーザーの指摘(2026年12月30日、壁すりぬけの作り直しで「同じ構図の繰り返しじゃない？」)。28画面のうち23画面が、
    「絵+下に名前」を上下2段に並べた形だった。消す回数と重なりだけを見ていて気づけなかった。
    """
    screens: list[tuple[int, list[tuple[str, float, float]]]] = []
    items: list[tuple[str, float, float]] = []
    total = 0
    for row in table_text.splitlines():
        m = re.match(r"(~?)(\d+):\s*(.*)", row)
        if not m:
            continue
        kind = re.split(r"[\s「]", m[3], maxsplit=1)[0]
        if not m[1] or re.match(r"消す(\s+全部)?\s*(@|$)", m[3]):
            items = []
            screens.append((int(m[2]), items))
        elif screens and kind not in ("消す", "薄く", "暗く", "戻す"):
            pos = re.search(r"位置=([\d.]+),([\d.]+)", m[3])
            items.append((kind, float(pos[1]), float(pos[2])) if pos else (kind, 50.0, 30.0))
            total += 1
    if total < 100:
        return None

    def shape(items: list[tuple[str, float, float]]) -> str:
        pics = [(x, y) for kind, x, y in items if kind in PICS]
        if any(kind in CHARTS for kind, _, _ in items):
            return ""
        rows: list[tuple[float, list[float]]] = []  # 同じ高さの絵をまとめた段
        for y, x in sorted((y, x) for x, y in pics):
            if rows and y - rows[-1][0] <= 7:
                rows[-1][1].append(x)
            else:
                rows.append((y, [x]))
        wide = [xs for _, xs in rows if len(xs) >= 2 and max(xs) - min(xs) >= 15]
        if len(wide) >= 2:
            return "上下2段に絵+名前"
        if wide and len(rows) == 1:
            return "左右に絵2つ" if len(pics) == 2 else "横に絵3つ以上"
        return ""

    notes, run = [], []
    shapes = [(at, shape(items)) for at, items in screens if items]
    lined = sum(bool(name) for _, name in shapes)
    if lined * 2 > len(shapes):
        notes.append(f"⚠ 絵を横に並べただけの画面が{len(shapes)}画面のうち{lined}画面。半分より少なくする")
    for at, name in shapes + [(0, "")]:
        if run and name != run[0][1]:
            if run[0][1] and len(run) >= 3:
                notes.append(f"⚠ 「{run[0][1]}」の画面が{len(run)}回続いている({'・'.join(str(a) for a, _ in run)}行)。"
                             "大きな図を育てる・表・縦の流れ・グラフ・棒・写真1枚などに変える")
            run = []
        run.append((at, name))
    return "\n".join(notes) or None


ICON_MAX = 22  # 1つの物の絵(fluent など)の高さの上限(画面の%)
FIGURE_MAX = 42  # 図そのものを見せる自作の図の高さの上限


def picture_note(table_text: str) -> str | None:
    """図解の回で、絵の大きさと使い方がいつもの形から外れている所を知らせる

    ユーザーの希望(2026年12月31日): 回ごとに絵の大きさが変わらないようにする。「イラストを並べて出すだけのやつもやめてほしい、
    連続で同じ並びで出したり」「同じいらすとなのに一回消して他のイラストを足す行為、もとのイラストはそのままで追加で増やして」
    「無理してすべてにイラストを付ける必要はない」(だから、文字だけの画面は知らせない)。
    """
    if sum(line.startswith("~") for line in table_text.splitlines()) < 100:
        return None
    big, again, rows = [], [], []
    screens: list[tuple[int, list[tuple[str, str]]]] = []
    spots: dict[int, set[str]] = {}  # 画面ごとの絵の置き場所(同じ場所で次の絵に替わるのは1つと数える)
    for line in table_text.splitlines():
        m = re.match(r"(~?)(\d+):\s*(.*)", line)
        if not m:
            continue
        at, body = int(m[2]), m[3]
        kind = re.split(r"[\s「]", body, maxsplit=1)[0]
        if not m[1] or re.match(r"消す(\s+全部)?\s*(@|$)", body):
            screens.append((at, []))
        elif kind == "絵" and screens:
            name = body.split("=", 1)[0].split()[1:]
            own = re.search(r"自作=(\S+)", body)
            key = own[1] if own else (re.search(r"=(fluent \S+)", body) or [0, " ".join(name)])[1]
            height = re.search(r"高さ=([\d.]+)", body)
            limit = FIGURE_MAX if own or "写真" in name else ICON_MAX
            if height and float(height[1]) > limit:
                big.append(at)
            if len(screens) > 1 and key in {k for w, k in screens[-2][1] if w == "絵"} and key not in {k for w, k in screens[-1][1] if w == "絵"}:
                again.append(at)
            screens[-1][1].append(("絵", key))
            spots.setdefault(len(screens), set()).add((re.search(r"位置=(\S+)", body) or [0, key])[1])
        elif screens and kind not in ("消す", "薄く", "暗く", "戻す"):
            screens[-1][1].append((kind, ""))
    run: list[int] = []
    for i, (at, items) in enumerate(screens + [(0, [])], 1):
        kinds = [k for k, _ in items]
        if len(spots.get(i, ())) + kinds.count("棒人間") >= 2 and set(kinds) <= {"絵", "棒人間", "文字"}:
            run.append(at)
            continue
        if len(run) >= 2:
            rows.append("・".join(map(str, run)))
        run = []
    notes = []
    if big:
        notes.append(f"⚠ 絵が大きすぎる({'・'.join(map(str, big))}行)。物の絵は{ICON_MAX}%、図は{FIGURE_MAX}%まで")
    if again:
        notes.append(f"⚠ 前の画面と同じ絵を、消してからもう一度出している({'・'.join(map(str, again))}行)。前の絵を残したまま書き足す")
    if rows:
        notes.append(f"⚠ 絵と名前を並べただけの画面が続いている({' / '.join(rows)}行)。矢印・線・表・棒でつなぐか、文字だけにする")
    return "\n".join(notes) or None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="区切り表の画像の切り替えが、台本の話とずれていないか確かめる")
    parser.add_argument("script", type=Path)
    parser.add_argument("table", type=Path)
    parser.add_argument("--all", action="store_true", help="警告のない画像も、セリフと一緒に全部出す")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    notes: list[str] = []
    images = check(args.script.read_text(encoding="utf-8"), args.table.read_text(encoding="utf-8"), notes)
    flagged = [img for img in images if img["warnings"]]
    for img in images:
        if not (args.all or img["warnings"]):
            continue
        print(f"\n[{img['no']}] {img['first']}〜{img['last']}行 {img['ja']}  (## {img['topic']})")
        for w in img["warnings"]:
            print(f"  ⚠ {w}")
        for offset, line in enumerate(img["lines"]):
            if line.get("head", True):
                print(f"    {img['first'] + offset}: {line['speaker']}「{line['text'][:40]}」")
    for note in notes:
        print(f"⚠ 図解 {note}")
    ending = ending_note(args.script.read_text(encoding="utf-8"))
    if ending:
        print(ending)
    opening = opening_note(args.script.read_text(encoding="utf-8"))
    if opening:
        print(opening)
    reimu = reimu_note(args.script.read_text(encoding="utf-8"))
    if reimu:
        print(reimu)
    rough = rough_note(args.script.read_text(encoding="utf-8"))
    if rough:
        print(rough)
    title = title_call_note(args.script.read_text(encoding="utf-8"), args.table.read_text(encoding="utf-8"))
    if title:
        print(title)
    chapter = chapter_card_note(args.table.read_text(encoding="utf-8"))
    if chapter:
        print(chapter)
    wipes = scene_count_note(args.script.read_text(encoding="utf-8"), args.table.read_text(encoding="utf-8"))
    if wipes:
        print(wipes)
    bare = picture_note(args.table.read_text(encoding="utf-8"))
    if bare:
        print(bare)
    layout = layout_note(args.table.read_text(encoding="utf-8"))
    if layout:
        print(layout)
    short = short_screens_note(args.table.read_text(encoding="utf-8"))
    if short:
        print(short)
    print(f"\n画像{len(images)}枚のうち、直したほうがよさそうな所があるのは{len(flagged)}枚です。")
    return 1 if flagged or notes or ending or opening or rough or title or chapter or wipes or bare or layout or short else 0


if __name__ == "__main__":
    raise SystemExit(main())
