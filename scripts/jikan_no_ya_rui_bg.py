# なぜ時間は未来にしか進まないのか のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/jikan_no_ya_rui_bg.py 出力フォルダ t_hourglass t_clock ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, deep black shadows, high contrast, epic painting"
P = {
 "t_hourglass": "a giant ancient hourglass floating in deep space, glowing golden sand falling, galaxies and nebula swirling inside the glass, cosmic light",
 "t_clock": "a huge old clock face with roman numerals cracking apart in outer space, golden gears flying away toward stars and a bright galaxy",
 "t_cup": "a white coffee cup falling and shattering in midair above a wooden table, coffee splashing frozen in time, old clock on the wall behind, warm lamp light",
 "t_milk": "milk pouring into a cup of black coffee, swirling white clouds spreading in the dark coffee, close-up, an old clock on a wooden table behind, warm lamp light",
 "t_bigbang": "the birth of the universe, a brilliant big bang explosion of light spreading galaxies across the dark cosmos, golden and blue glow",
 "t_demon": "a small horned demon sitting on a glowing box opening a tiny door between two chambers full of glowing particles, old laboratory, candle light",
}
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
