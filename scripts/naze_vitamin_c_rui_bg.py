# なぜ人間はビタミンCを作れないのか のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/naze_vitamin_c_rui_bg.py 出力フォルダ v_ship v_lab v_glow --1枚
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden light, deep black shadows, high contrast, epic historical painting"
P = {
 # 重厚: 嵐の海を進む大航海時代の帆船(壊血病で船乗りが倒れた時代)
 "v_ship": "an old wooden sailing ship of the age of exploration in a stormy dark ocean, huge waves, lanterns glowing on deck, sailors, dramatic cloudy sky",
 # 重厚: 古い実験室とレモン・オレンジ(ビタミンCの正体を探した研究)
 "v_lab": "an old 19th century laboratory with glass flasks, a wooden table piled with lemons and oranges, candle light, a scientist in the shadows",
 # 光る: 真ん中に山盛りの光るレモン(ユーザー「背景真ん中にたくさんのれもんにして」2026年12月19日)
 "v_lemons": "a large pile of many glowing bright yellow lemons in the center, radiant golden light from the lemons, heaped on an old wooden table in a dark room, dark heavy oil painting background, deep shadows",
 # 光る: 闇の中で1つだけ金色に光るレモン(主役を1点だけ光らせる)
 "v_glow": "single glowing bright yellow lemon as the focal point, radiant golden light from the lemon, on an old wooden table in a dark room, dark heavy oil painting background, deep shadows",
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
