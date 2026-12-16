# なぜ人はウソをつくのかのるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/naze_uso_rui_bg.py 出力フォルダ u_mask u_judge ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, warm golden candle light, deep black shadows, high contrast, epic historical painting"
P = {
 "u_mask": "a smiling nobleman holding a white venetian mask beside his face at a candlelit masquerade ball, crowd of masked people behind him",
 "u_whisper": "two people whispering secrets behind their hands in a dark old tavern, one smiling slyly, candle light",
 "u_judge": "a stern old judge staring closely at the face of a nervous man in a dark courtroom, candle light",
 "u_child": "a small child secretly peeking at a toy behind a chair in an old victorian room, looking guilty",
 "u_bird": "a black drongo bird perched on a dry branch above a group of meerkats in the kalahari desert at sunset",
 "u_hands": "two smiling noblemen shaking hands in a candlelit hall, each secretly crossing his fingers behind his back, sly eyes, other guests watching",
 "u_cards": "a group of sly smiling men and women around a candlelit card table, each hiding a card behind their back and glancing at each other with false smiles",
 "u_crowd": "a large crowd of people in an old city square, one man in the center hiding a sly smile behind a white mask",
}
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
