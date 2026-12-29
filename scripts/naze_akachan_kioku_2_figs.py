"""赤ちゃんの記憶の回(2回目)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_akachan_kioku_2_figs.py scripts/naze_akachan_kioku_2_scenes.txt <作業フォルダ>
色: 黄=思い出・ケーキの家、緑=新しい神経・新しい道。部品と多くの絵は前の版 naze_akachan_kioku_figs.py を使い、家の名前と熱気球だけ変える"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("ak", Path(__file__).with_name("naze_akachan_kioku_figs.py"))
ak = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ak)
F, W, INK, g, SK = ak.os_.FIG, ak.W, ak.INK, ak.g, ak.SK
for k in [k for k in F if k.startswith("town")]:
    vb, s = F[k]
    F[k] = (vb, s.replace("思い出の家", "ケーキの家"))


def balloon():
    """熱気球のかごに乗った子ども(120×150)"""
    s = f'<path d="M60 4Q112 6 112 54Q108 82 76 104H44Q12 82 8 54Q8 6 60 4Z" fill="{ak.RD}" {W}/>'
    s += f'<path d="M60 4Q34 30 50 104H70Q86 30 60 4Z" fill="{ak.Y}"/><path d="M60 4Q18 24 44 104" stroke="#fff" stroke-width="3" fill="none"/><path d="M60 4Q102 24 76 104" stroke="#fff" stroke-width="3" fill="none"/>'
    s += f'<path d="M46 104L42 132M74 104L78 132" stroke="{INK}" stroke-width="2.5"/><circle cx="60" cy="122" r="10" fill="{SK}" stroke="{INK}" stroke-width="2"/><circle cx="56.500" cy="121" r="1.500" fill="{INK}"/><circle cx="63.500" cy="121" r="1.500" fill="{INK}"/><path d="M56 126Q60 129 64 126" stroke="{INK}" stroke-width="1.800" fill="none"/>'
    return s + f'<rect x="40" y="131" width="40" height="22" rx="4" fill="#B9783F" {W}/>'


F["balloon_photo"] = ("-4 -4 208 178", f'<rect width="200" height="170" fill="#fff" stroke="#B8C2D0" stroke-width="2"/><rect x="10" y="10" width="180" height="150" fill="#8CC8EE"/><path d="M10 134Q60 112 110 130Q150 118 190 132V160H10Z" fill="#6FAE62"/><ellipse cx="40" cy="42" rx="20" ry="8" fill="#fff"/><ellipse cx="166" cy="64" rx="17" ry="7" fill="#fff"/>' + g(48, 14, balloon(), .88))
F["balloon_think"] = ("-4 -4 208 178", f'<ellipse cx="100" cy="74" rx="96" ry="72" fill="#F2F6FB" {W}/><circle cx="48" cy="150" r="12" fill="#F2F6FB" {W}/><circle cx="26" cy="166" r="6" fill="#F2F6FB" {W}/>' + g(52, 6, balloon(), .84))
F["people20"] = ("-3 -3 404 132", "".join(g(i % 10 * 40, i // 10 * 70, ak.PERSON(ak.Y if i < 10 else ak.GY)) for i in range(20)))
if __name__ == "__main__":
    ak.os_.main()
