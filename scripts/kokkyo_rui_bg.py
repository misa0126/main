# 国境は誰が決めたのかのるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/kokkyo_rui_bg.py 出力フォルダ k_table k_ruler ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden candle light, deep black shadows, high contrast, epic historical painting"
P = {
 "k_table": "nineteenth century european diplomats in black suits standing around a huge table with a large map of africa, drawing borders, grand palace hall with chandeliers",
 "k_ruler": "an old map of africa spread on a wooden desk, a long brass ruler and a quill pen drawing a straight line across it, candle and ink bottle",
 "k_desert": "endless golden sand dunes of the sahara desert with a long straight line of border stones stretching to the horizon, caravan of camels",
 "k_pope": "a renaissance pope in red and white robes pointing at a large old globe in a dark vatican hall, sailing ship model on the table",
 "k_stone": "an old carved stone border marker on a misty mountain pass, two valleys on each side, ancient road",
}
# 地図の背景(2026年12月17日、ユーザーの希望「背景は地図で」)
P.update({
 "m_world": "a large antique world map with colorful country borders and coastlines spread across a dark wooden desk, compass and brass instruments at the edges, close-up",
 "m_africa": "an antique map of the african continent with sharp straight colonial borders drawn in red ink, aged parchment, close-up, filling the frame",
})
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
