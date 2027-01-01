"""No.13 砂糖玉の自作の絵(2027年1月1日に描き直した分)。naze_giyaku_3_figs.py に足す。
PYTHONPATH=. python scripts/giyaku_b_figs.py scripts/naze_giyaku_3_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("giyaku", Path(__file__).with_name("naze_giyaku_3_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK = n.os_, "#23262E"
V = dict(getattr(n, "F", None) or getattr(n, "V", None) or os_.FIG)
BL, YE, PK = "#7FD4F5", "#FFE45C", "#FF8082"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
LL = lambda d, c, w=6, e="": (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
                              f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')


def put(key, x, y, h):
    b = [float(v) for v in V[key][0].split()]
    return f'<svg x="{x}" y="{y}" width="{h*b[2]/b[3]:.1f}" height="{h}" viewBox="{V[key][0]}">{V[key][1]}</svg>'


# もう1段あると思って出した足。段はない
V["dan"] = ("0 0 560 270", f'<path d="M10 250V60H110V110H210V160H310V250Z" fill="#B98D5A" {K}/><path d="M10 60H110M110 110H210M210 160H310" stroke="#E6BE8A" stroke-width="10"/><path d="M0 252H550" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M312 206H410V250" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="11 10"/>'
            + f'<path d="M338 40L352 128Q354 142 344 148V172H440Q446 150 424 142L394 130L388 36Z" fill="#4F7FC2" {K}/><path d="M344 148Q380 166 440 158V176H344Z" fill="#fff" {K}/>' + LL("M468 110V190M450 172L468 192L486 172", PK, 7))


def karada(shimeru):
    """腕の痛みが背骨の関所をとおって脳へのぼる。締めると細くなる"""
    w = 5 if shimeru else 13
    s = (f'<path d="M330 20Q420 20 420 96Q420 150 384 164V186Q520 196 540 320H150Q160 210 276 188V164Q240 150 240 96Q240 20 330 20Z" fill="#F3CFA6" {K}/><path d="M164 250Q90 250 30 286L44 320H170Z" fill="#F3CFA6" {K}/>'
         + put("brain_make" if shimeru else "brain_lit", 268, 34, 92) + f'<path d="M330 150V316" stroke="#fff" stroke-width="26" stroke-dasharray="16 7"/>')
    s += LL("M70 286Q180 262 312 246", PK, 13) + LL("M330 232V136", PK, w)
    s += f'<rect x="270" y="222" width="28" height="50" rx="6" fill="#B98D5A" {K}/><rect x="362" y="222" width="28" height="50" rx="6" fill="#B98D5A" {K}/>'
    s += (f'<rect x="296" y="236" width="68" height="20" rx="6" fill="{YE}" {K}/>' + LL("M392 120Q420 170 396 212M378 196L395 214L412 194", YE, 7)) if shimeru else ""
    return ("0 0 560 330", s + f'<circle cx="62" cy="288" r="18" fill="#E0323C" {K}/>')


V["kara0"], V["kara1"] = karada(False), karada(True)

# 1階だけ・2階だけ・両方
V["narabu"] = ("0 0 640 230", put("house_both", 20, 30, 180) + put("house_2", 232, 30, 180) + put("house_1", 440, 30, 180))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
