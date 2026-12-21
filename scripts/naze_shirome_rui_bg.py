# なぜ人間だけ白目がはっきり見えるのか のるーい風サムネの背景(重厚な油絵。sd-turbo で 768x432 → 1280x720 に広げて img2img)
# python scripts/naze_shirome_rui_bg.py 出力フォルダ s_heavy s_glow s_chimp s_human
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, deep black shadows, high contrast, epic painting"
P = {
 # 重厚: 闇の中で見つめ合う人間とチンパンジーの顔(白目のある目とない目) → チンパンジーの顔だけになり目も増えたので使わない
 "s_heavy": "close-up of a human face and a chimpanzee face side by side looking at each other in darkness, detailed eyes, warm candle light",
 # 重厚: 闇に半分沈んだ人の顔が横目で見る(白目で視線が分かる)
 "s_heavy2": "portrait of a mysterious man, face half hidden in deep shadow, his two eyes glancing sideways, white of the eyes visible, single candle light, renaissance oil painting",
 # 光る: 闇の中で1つだけ光る人間の目(白目がくっきり)
 "s_glow": "single glowing human eye with bright white sclera as the focal point, extreme close-up, radiant light from the eye, dark heavy oil painting background, deep shadows",
 # 比べ図の左: チンパンジーの目のアップ(白目が見えない茶色い目)
 "s_chimp": "extreme close-up portrait of a chimpanzee face looking to the right, dark brown eyes with no white visible, warm light",
 # 比べ図の右: 人間の目のアップ(白目がはっきり)
 "s_human": "extreme close-up portrait of a human face looking to the right, eyes with clearly visible bright white sclera, warm light",
}
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
