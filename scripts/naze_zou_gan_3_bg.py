"""ゾウとがんの回のサムネ4回目の絵(dreamshaper-xl-v2-turbo。float32 で動かす)。python scripts/naze_zou_gan_3_bg.py 出力フォルダ 名前:種 …"""
import gc, sys, time

import torch
from diffusers import DPMSolverSinglestepScheduler, StableDiffusionXLPipeline, UNet2DConditionModel

torch.set_num_threads(4)
M = "Lykon/dreamshaper-xl-v2-turbo"
S = ", epic concept art, digital painting, dramatic lighting, rich colors, masterpiece, highly detailed"
N = "text, letters, watermark, signature, blurry, deformed, extra limbs, extra trunk, extra legs, two heads, blood, gore"
P = {
    "xray": "giant glowing blue x-ray film of an elephant head skull with tusks, hanging on a dark wall like a huge light box, tiny silhouettes of doctors in white coats standing below looking up at it, dark laboratory, wide shot" + S,
    "arashi": "one mighty elephant charging forward out of darkness, front view, golden glowing light around its body, surrounded by a storm of floating crimson glowing spiky cells, teal and crimson" + S,
    "hito": "tiny scientist with a lantern looking up at a colossal elephant head emerging from dark blue mist, one glowing golden eye, enormous scale, wide shot, upward view" + S,
    "me": "extreme close-up of an elephant eye and wrinkled skin, side view, eye in the upper center, the iris glowing like an amber galaxy, emerald green shadows" + S,
    "sukeru": "a transparent glass elephant standing in the dark, side view, its body filled with thousands of tiny glowing golden cells like stars, deep purple background, reflection on the floor" + S,
}
# 文章だけ先に数字にして捨て、絵を描く部分は float32 で読む(bfloat16 のままだと、この作業場所では1枚6分かかった)
with torch.no_grad():
    e = StableDiffusionXLPipeline.from_pretrained(M, unet=None, vae=None, torch_dtype=torch.float32, variant="fp16")
    emb = {k: e.encode_prompt(P[k], negative_prompt=N, device="cpu") for k in {a.split(":")[0] for a in sys.argv[2:]}}
del e; gc.collect()
unet = UNet2DConditionModel.from_pretrained(M, subfolder="unet", torch_dtype=torch.float32, variant="fp16", low_cpu_mem_usage=True)
p = StableDiffusionXLPipeline.from_pretrained(M, unet=unet, text_encoder=None, text_encoder_2=None, torch_dtype=torch.float32, variant="fp16")
p.scheduler = DPMSolverSinglestepScheduler.from_config(p.scheduler.config, use_karras_sigmas=True)
p.vae.enable_tiling(); p.set_progress_bar_config(disable=True)
print("loaded", flush=True)
for a in sys.argv[2:]:
    k, i = a.split(":"); t = time.time()
    q, n, qp, np_ = emb[k]
    p(prompt_embeds=q, negative_prompt_embeds=n, pooled_prompt_embeds=qp, negative_pooled_prompt_embeds=np_, num_inference_steps=6, guidance_scale=2.0, width=1024, height=576,
      generator=torch.Generator().manual_seed(int(i))).images[0].save(f"{sys.argv[1]}/{k}{i}.png")
    print(a, round(time.time() - t), flush=True)
