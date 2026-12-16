# 宗教の食タブー(タコ焼き版)のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/shukyo_shoku_tabu_rui_bg.py 出力フォルダ r_feast r_animals ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden candle light, deep black shadows, high contrast, epic historical painting"
P = {
 "r_feast": "an ancient middle eastern feast table with roast pork, bread, fish, shrimp and octopus, robed old priests standing behind it in a dim stone temple",
 "r_animals": "a pig, a cow, a sheep and a camel standing together in front of an ancient stone temple in the desert at sunset",
 "r_cow": "a sacred white cow standing calmly in a crowded old indian street at sunset, temples and people around, warm dust in the air",
 "r_pig": "a lonely pig standing in an ancient desert village at dusk, robed shepherds with sheep watching it from a distance",
 "r_scroll": "an old parchment scroll of ancient law unrolled on a wooden table beside a roast pig, an octopus and a bowl of fish, candle light",
}
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
