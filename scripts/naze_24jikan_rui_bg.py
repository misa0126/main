# なぜ1日は24時間、1週間は7日なのか のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/naze_24jikan_rui_bg.py 出力フォルダ t_egypt t_babylon ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden light, deep black shadows, high contrast, epic historical painting"
P = {
 # 案1: エジプトの神官が夜空の星で時間を数える(24時間の始まり)
 "t_egypt": "ancient egyptian priests on top of a temple at night pointing at bright stars rising over the pyramids, a huge starry sky, a giant glowing sundial clock in the sky",
 # 案2: バビロニアの天文学者と粘土板(60進法)
 "t_babylon": "ancient babylonian astronomers writing numbers on clay tablets on a ziggurat at night under the moon and stars, oil lamps",
 # 案3: 巨大な古い時計と星空(時計の数字の正体)
 "t_clock": "a gigantic ancient golden clock face with roman numerals standing in a desert at night under the milky way, tiny people looking up at it",
 # 案4: 古代ローマの街の上に並ぶ7つの星(曜日)
 "t_planets": "seven bright planets the sun and the moon lined up in the evening sky above an ancient roman city with temples and columns, astrologers on a rooftop",
 # 案5: フランス革命の群衆と10時間の時計
 "t_revolution": "french revolution crowd with tricolor flags in a paris square in 1793 gathered under a big clock tower, smoke and evening sky",
 # 2026年12月18日「なぜ1日は24時間なのか？」: 主役を1点だけ光らせた版(重厚な油絵はそのまま)
 # 光る時計: 24時間の文字盤の時計が1つだけ金色に光る
 "g_clock": "single glowing golden 24-hour clock face as the focal point, bright radiant golden light from the clock, floating over ancient egyptian pyramids in a dark night desert, dark heavy oil painting background",
 # 光る日時計: 古代エジプトの日時計が1つだけ光る
 "g_sundial": "single glowing golden ancient egyptian sundial as the focal point, bright radiant light, half sun half moon sky behind it, dark heavy oil painting background, deep shadows",

 # 2026年12月19日「なぜ1日は24時間なのか？」の3枚(使用量を減らすため、1ワード1枚。`--1枚` を付けて実行)
 # 重厚: 昼と夜で半分ずつに分かれた空の下のエジプトの神殿(24＝昼12＋夜12)
 "n_daynight": "ancient egyptian temple and pyramids under a sky split in half, left half bright golden sunset day, right half dark night full of stars, epic wide landscape",
 # 重厚: 古代の天文台で星を見上げて時を数える神官たち
 "n_priests": "ancient egyptian priests on a stone rooftop at night looking up at a sky full of bright stars, holding torches, giant moon, temple columns",
 # 光る: 闇の中に1つだけ光る金色の24時間の文字盤(数字の24)
 "n_glow24": "single glowing golden clock dial with 24 hour marks as the focal point, bright radiant golden light, ancient stone ruins in a dark night, dark heavy oil painting background, deep shadows",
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
