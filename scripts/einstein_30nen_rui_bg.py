# アインシュタインが解けなかった問題 のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# ユーザー「背景は悩んでるアインシュタイン」(2026年12月20日)
# python scripts/einstein_30nen_rui_bg.py 出力フォルダ e_desk e_board e_glow
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden light, deep black shadows, high contrast, epic historical painting"
EIN = "Albert Einstein, old physicist with wild messy white hair and white mustache, "
P = {
 # 重厚: 書斎の机で頭を抱えて悩むアインシュタイン
 "e_desk": EIN + "troubled and worried, holding his head in his hand, sitting at a wooden desk piled with papers in a dark study, candle light",
 # 重厚: 数式だらけの黒板の前で考え込むアインシュタイン
 "e_board": EIN + "deep in thought, troubled face, standing in front of a large blackboard covered with equations, dark room, dim light",
 # 光る: 闇の中で、目の前に1つだけ光る数式を見つめて悩むアインシュタイン
 "e_glow": EIN + "troubled and thinking, staring at a single glowing golden equation floating in the air as the focal point, radiant light on his face, dark heavy oil painting background, deep shadows",
}
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
