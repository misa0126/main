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
 # 2026年12月19日「時間はなぜ戻らないのか？」の3枚(1ワード1枚。`--1枚` を付けて実行)
 # 重厚: 宇宙の中で砂が落ちきる巨大な砂時計(戻らない時間)
 "r_hourglass": "a giant ancient hourglass standing on a dark rocky cliff in front of a vast cosmos, golden sand pouring down, nebula and galaxies in the sky, epic wide landscape",
 # 重厚: 割れて床に散らばった皿と、壁の古い時計(壊れたものは戻らない)
 "r_plate": "a shattered white porcelain plate scattered on an old wooden floor in a dark room, an old pendulum clock on the wall behind, a single candle light",
 # 光る: 闇の中に1つだけ光る金色の砂時計
 "r_glowglass": "single glowing golden hourglass as the focal point, bright radiant golden light from the falling sand, dark ancient stone room, dark heavy oil painting background, deep shadows",
 # 2026年12月19日 ユーザー「時間がもどらない背景がいい」で作り直した3枚(--1枚)
 # 重厚: 割れて止まった懐中時計と、散った枯れたバラの花びら(壊れたもの・散ったものは戻らない)
 "r2_brokenwatch": "a shattered antique pocket watch lying on an old wooden table, broken glass and scattered gears, a withered dead rose with fallen dry petals beside it, single candle light",
 # 重厚: 落ちきった砂時計の横で、若い頃の写真と老人の手(過ぎた時間は戻らない)
 "r2_oldhands": "wrinkled old hands holding a faded old photograph of a young couple, an hourglass with all the sand fallen to the bottom on the table, dim warm window light",
 # 光る: 闇の中で1つだけ光る、針が前にしか進まない金色の時計(後ろに砕けた破片)
 "r2_glowclock": "single glowing golden clock face as the focal point, bright radiant golden light, shattered fragments of the clock flying away behind it into darkness, dark heavy oil painting background, deep shadows",
 "t_demon": "a small horned demon sitting on a glowing box opening a tiny door between two chambers full of glowing particles, old laboratory, candle light",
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
