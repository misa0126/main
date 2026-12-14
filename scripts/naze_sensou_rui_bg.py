# 背景の絵を作る(sd-turbo で 768x432 を作り、1280x720 に広げて img2img でもう一度描き込み、くっきりさせる)
# python scripts/naze_sensou_rui_bg.py 出力フォルダ h_eras h_two ...
import sys, torch
OUT = sys.argv[1]
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
t2i = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
i2i = AutoPipelineForImage2Image.from_pipe(t2i)
STY = ", bright vivid saturated colors, colorful anime style digital painting, sunlight, highly detailed, sharp focus, epic, masterpiece, concept art"
P = {
 "h_eras": "soldiers from every era of human history standing together, caveman with spear, roman legionary, samurai, medieval knight, modern soldier with rifle, blue sky",
 "h_march": "a huge army of modern soldiers marching with flags across a sunny green field, tanks behind them, blue sky with white clouds",
 "h_earth": "planet earth surrounded by tanks, fighter jets and soldiers fighting all over the world, bright blue ocean, colorful explosions",
 "h_two": "two big armies of soldiers charging at each other on a battlefield, red uniforms versus blue uniforms, sunny sky, smoke",
 "h_tribe": "prehistoric humans tribes fighting each other with spears and stones on a bright sunlit savanna, blue sky",
}
# 重厚な版(2026年12月14日「ポップな感じじゃなくて重厚感ある感じで」)。キーが d_ で始まるものは油絵の重い絵にする
HEAVY = ", cinematic dramatic oil painting, masterpiece, highly detailed, sharp focus, dark moody atmosphere, burning orange fire light, deep black shadows, thick smoke, high contrast, epic war painting"
P.update({
 "d_trench": "soldiers in a muddy world war trench under a burning red sky, barbed wire, smoke, silhouettes of soldiers going over the top",
 "d_ruins": "soldiers walking through a ruined burning city at dusk, huge columns of black smoke, rubble and broken buildings",
 "d_clash": "two vast ancient armies clashing on a huge battlefield under dark storm clouds, dust, fire and spears",
 "d_helmet": "a lone soldier helmet resting on a rifle stuck in the ground on an empty battlefield at sunset, smoke drifting",
 "d_earth": "planet earth seen from space with fires and smoke of war burning across the continents, dark dramatic space",
 "d_eras": "silhouettes of warriors from every era of history standing in a row, caveman with spear, roman soldier, medieval knight, samurai, modern soldier, against a burning red sky",
})
for k in sys.argv[2:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        sty = HEAVY if k.startswith("d_") else STY
        im = t2i(P[k] + sty, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        im.save(f"{OUT}/{k}_{s}_small.png")
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + sty, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"{OUT}/{k}_{s}.png"); print(k, s, flush=True)
