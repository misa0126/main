import sys, torch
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
for k in sys.argv[1:]:
    for s in range(3):
        g = torch.Generator().manual_seed(s * 11 + 5)
        im = t2i(P[k] + STY, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g).images[0]
        im.save(f"bg/{k}_{s}_small.png")
        big = im.resize((1280, 720), resample=3)
        g = torch.Generator().manual_seed(s)
        im2 = i2i(P[k] + STY, image=big, num_inference_steps=4, strength=0.5, guidance_scale=0.0, width=1280, height=720, generator=g).images[0]
        im2.save(f"bg/{k}_{s}.png"); print(k, s, flush=True)
