"""大塚周夫(その2)のサムネ3案。使い方: PYTHONPATH=. python scripts/otsuka_chikao_2_thumb.py 写真フォルダ 出力フォルダ
写真フォルダ: wakai.png(若い顔写真) / butai.png(手ぬぐい姿) / bannen.png(晩年の正面)。小さい写真は upscale で4倍にしたもの"""
import sys
from pathlib import Path

from material_collector.thumb_kao import make

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
N = "大塚 周夫"
make(src / "butai.png", "売れたのに36歳で無収入", N, out / "大塚周夫_サムネ_案1.jpg", (919, 485), 0.95, "驚き", "焦り", eye_at=(730, 290), contrast=1.35)
make(src / "wakai.png", "妻が泣いても見習いに戻る", N, out / "大塚周夫_サムネ_案2.jpg", (660, 642), 0.72, "怒り", "焦り", contrast=1.4)
make(src / "bannen.png", "断った仕事で伝説になった", N, out / "大塚周夫_サムネ_案3.jpg", (803, 720), 0.66, "驚き", "にやり", eye_at=(640, 285), contrast=1.2, side=0.88)
