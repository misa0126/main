"""ペストの仮面の回のサムネ2回目の絵を作る(dreamshaper-xl-v2-turbo。sd-turbo よりずっときれいで、1枚約1分。メモリを約10GB使うので1つずつ動かす)。
python scripts/naze_pest_kamen_2_bg.py 出力フォルダ machi:2 hitomi:2 karasu:1   … 名前:種(使ったのはこの3枚)"""
import sys,torch,time
from diffusers import StableDiffusionXLPipeline,DPMSolverSinglestepScheduler
torch.set_num_threads(4)
p=StableDiffusionXLPipeline.from_pretrained("Lykon/dreamshaper-xl-v2-turbo",torch_dtype=torch.bfloat16,variant="fp16")
p.scheduler=DPMSolverSinglestepScheduler.from_config(p.scheduler.config,use_karras_sigmas=True)
p.vae.to(torch.float32);p.vae.enable_tiling()
print("loaded",flush=True)
dec=p.vae.decode
p.vae.decode=lambda z,**k:dec(z.float(),**k)
S=", epic concept art, digital painting, dramatic lighting, rich colors, masterpiece, highly detailed"
N="text, letters, watermark, signature, blurry, deformed, extra limbs, blood, corpse"
P={"machi":"lone plague doctor with long beak mask, wide brim hat and black cloak holding a lantern, standing in a foggy medieval stone street at night, huge full moon behind him, small figure in upper center, wide shot, deep blue and golden light"+S,
"hitomi":"front view of a plague doctor leather beak mask filling the frame, two big round glass goggles glowing with orange candle flames, very long beak pointing straight down in the center, black hood, crimson red background, symmetrical"+S,
"karasu":"plague doctor in long beak mask seen from the side, a giant black crow with spread wings behind him, pale golden sunset sky, flying crows, feathers"+S}
for a in sys.argv[2:]:
  k,i=a.split(":");t=time.time()
  w,h=(1024,832) if k=="hitomi" else (1024,576)
  p(P[k],negative_prompt=N,num_inference_steps=6,guidance_scale=2.0,width=w,height=h,generator=torch.Generator().manual_seed(int(i))).images[0].save(f"{sys.argv[1]}/{k}{i}.png");print(a,time.time()-t,flush=True)
