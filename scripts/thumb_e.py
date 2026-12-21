"""サムネの主役の絵を作る(sd-turbo。版画風か水彩風)。伸びた雑学サムネの絵の質感に合わせる。

    pip install torch --index-url https://download.pytorch.org/whl/cpu ; pip install diffusers transformers accelerate
    python scripts/thumb_e.py <出力フォルダ> 版画 "chimp=portrait of a chimpanzee head facing forward, dark eyes"
1つのワードで3枚(<名前>_0〜2.png)作るので、並べて見て1枚選び、もう一度かくと 896×896 でくっきりする:
    python scripts/thumb_e.py <出力フォルダ> 大きく <名前>_1.png "portrait of a chimpanzee face"
3枚で約30秒、大きくは1枚約20秒。指・足の数や、左右の目の形がおかしい絵は選ばない。
"""
import sys

STYLE = {
    "版画": ", vintage 19th century scientific engraving, fine crosshatching ink lines, hand colored, plain white background",
    "水彩": ", watercolor and ink storybook illustration, brown ink outlines, detailed fur, soft muted colors, natural history field guide, plain white background",
}


def main(out, mode, *args):
    import torch
    from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
    from PIL import Image
    kw = dict(num_inference_steps=4, guidance_scale=0.0)
    if mode == "大きく":
        pipe = AutoPipelineForImage2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
        im = Image.open(f"{out}/{args[0]}").resize((896, 896), Image.LANCZOS)
        pipe(args[1] + STYLE["版画"], image=im, strength=0.3, generator=torch.Generator().manual_seed(1), **kw).images[0].save(f"{out}/big_{args[0]}")
        return
    pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
    for a in args:
        name, prompt = a.split("=", 1)
        for s in range(3):
            g = torch.Generator().manual_seed(s * 11 + 5)
            pipe(prompt + STYLE[mode], width=512, height=512, generator=g, **kw).images[0].save(f"{out}/{name}_{s}.png")


if __name__ == "__main__":
    main(*sys.argv[1:])
