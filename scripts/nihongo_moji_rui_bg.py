# 日本語の文字が3種類ある理由 のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/nihongo_moji_rui_bg.py 出力フォルダ n_heian n_monk ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden candle light, deep black shadows, high contrast, epic historical painting"
P = {
 "n_heian": "a heian era japanese court lady in layered silk kimono writing with a calligraphy brush on paper at a low wooden desk, inside an old japanese palace room",
 "n_monk": "an old japanese buddhist monk writing notes with a brush between the lines of a chinese scroll in a dim wooden temple, stacks of old books",
 "n_brush": "a calligraphy brush, an ink stone and old japanese handwritten scrolls spread on a dark wooden table, ink splashes",
 "n_meiji": "meiji era japanese scholars in western suits arguing around a table piled with old books and papers in a dark study, a gas lamp",
 "n_scribe": "an ancient japanese scribe in a robe carving characters into an iron sword by torchlight in an ancient workshop",
}
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
