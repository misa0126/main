# なぜ人間には尻尾がないのか のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/naze_shippo_rui_bg.py 出力フォルダ s_jungle s_cliff s_glow --1枚
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden light, deep black shadows, high contrast, epic historical painting"
P = {
 # 重厚: 霧の原始の森で、太い枝にすわる尻尾のない類人猿(尻尾が消えた2500万年前)
 "s_jungle": "an ancient tailless ape sitting on a thick tree branch in a misty prehistoric jungle at dusk, giant trees, rays of light through the fog",
 # 重厚: 尻尾の長いサルと尻尾のない類人猿が同じ枝の上で向き合う(尻尾のあるなしで分かれた)
 "s_cliff": "a long-tailed monkey and a tailless ape sitting side by side on a huge jungle branch, silhouetted against a stormy orange sunset sky",
 # 光る: 闇の森の中で1つだけ金色に光るDNAの二重らせん(尻尾を消した遺伝子)
 "s_glow": "single glowing golden DNA double helix as the focal point, radiant golden light, floating in a dark ancient jungle, dark heavy oil painting background, deep shadows",
  # 光る(作り直し): 真ん中に1本だけ、縦にのびる金色のDNA(s_glow は何本もからまった)
 "s_glow2": "one single vertical glowing golden DNA double helix standing in the center of the picture, radiant golden light, empty dark ancient jungle around it, nothing else, dark heavy oil painting background, deep black shadows",
  # 光る(作り直し2): 闇の森で1本だけ金色に光るサルの尻尾(DNAはどうしても何本も描かれた)
 "s_tail": "a dark silhouette of a monkey sitting on a branch with a single long curling tail glowing bright golden as the focal point, radiant golden light from the tail, dark ancient jungle, dark heavy oil painting background, deep black shadows",
}
ONE = "--1枚" in sys.argv
for k in [a for a in sys.argv[2:] if a != "--1枚"]:
    for s in range(1 if ONE else 3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)

