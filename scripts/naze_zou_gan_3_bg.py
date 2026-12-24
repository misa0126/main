"""ゾウとがんの回のサムネ4回目の絵(dreamshaper-xl-v2-turbo。1枚約1分)。python scripts/naze_zou_gan_3_bg.py 出力フォルダ 名前:種 …"""
import sys, time

import torch
from diffusers import DPMSolverSinglestepScheduler, StableDiffusionXLPipeline

torch.set_num_threads(4)
p = StableDiffusionXLPipeline.from_pretrained("Lykon/dreamshaper-xl-v2-turbo", torch_dtype=torch.bfloat16, variant="fp16")
p.scheduler = DPMSolverSinglestepScheduler.from_config(p.scheduler.config, use_karras_sigmas=True)
p.vae.to(torch.float32); p.vae.enable_tiling()
dec = p.vae.decode
p.vae.decode = lambda z, **k: dec(z.float(), **k)
p.set_progress_bar_config(disable=True)
S = ", epic concept art, digital painting, dramatic lighting, rich colors, masterpiece, highly detailed"
N = "text, letters, watermark, signature, blurry, deformed, extra limbs, extra trunk, extra legs, two heads, blood, gore"
P = {
    "xray": "huge glowing blue x-ray image of a whole elephant skeleton on a giant dark wall, tiny silhouettes of doctors in white coats standing below looking up at it, dark laboratory, wide shot" + S,
    "arashi": "one mighty elephant charging forward out of darkness, front view, golden glowing light around its body, surrounded by a storm of floating crimson glowing spiky cells, teal and crimson" + S,
    "hito": "tiny scientist with a lantern looking up at a colossal elephant head emerging from dark blue mist, one glowing golden eye, enormous scale, wide shot, upward view" + S,
    "me": "extreme close-up of an elephant eye and wrinkled skin, side view, eye in the upper center, the iris glowing like an amber galaxy, emerald green shadows" + S,
    "sukeru": "a transparent glass elephant standing in the dark, side view, its body filled with thousands of tiny glowing golden cells like stars, deep purple background, reflection on the floor" + S,
}
for a in sys.argv[2:]:
    k, i = a.split(":"); t = time.time()
    p(P[k], negative_prompt=N, num_inference_steps=6, guidance_scale=2.0, width=1024, height=576, generator=torch.Generator().manual_seed(int(i))).images[0].save(f"{sys.argv[1]}/{k}{i}.png")
    print(a, round(time.time() - t), flush=True)
