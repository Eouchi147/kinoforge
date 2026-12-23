#!/bin/bash
# make.sh <job.json> <id>: paint one picture on a free runner (Z-Image-Turbo, Apache 2.0, stable-diffusion.cpp), enlarge it, and estimate its depth
set -e; J=$1; ID=$2; H=https://huggingface.co; mkdir -p m out
get() { [ -s "$2" ] || curl -fsSL --retry 6 --retry-all-errors -o "$2" "$1"; }
if [ ! -x sd/sd-cli ]; then
  U=$(gh api repos/leejet/stable-diffusion.cpp/releases/latest --jq '.assets[].browser_download_url' | grep -iE 'linux.*x86_64' | grep -viE 'vulkan|rocm|cuda|sycl' | head -1); echo "engine $U"
  curl -fsSL "$U" -o sd.zip; mkdir -p sd; (unzip -qjo sd.zip -d sd || tar xf sd.zip -C sd --strip-components=1); chmod +x sd/*
fi
get $H/leejet/Z-Image-Turbo-GGUF/resolve/main/z_image_turbo-Q5_0.gguf m/z.gguf || get $H/leejet/Z-Image-Turbo-GGUF/resolve/main/z_image_turbo-Q4_K.gguf m/z.gguf
get $H/unsloth/Qwen3-4B-Instruct-2507-GGUF/resolve/main/Qwen3-4B-Instruct-2507-Q4_K_M.gguf m/q.gguf
get $H/Comfy-Org/z_image_turbo/resolve/main/split_files/vae/ae.safetensors m/ae.safetensors
get https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth m/up2.pth
eval "$(python3 - "$J" "$ID" <<'P'
import json,shlex,sys
j=json.load(open(sys.argv[1]));i=j['items'][sys.argv[2]]
w,h=i.get('size') or j['size']
print('W=%d H=%d SEED=%d STEPS=%d PROMPT=%s'%(w,h,i.get('seed',7),i.get('steps',j.get('steps',8)),shlex.quote(i['p']+' '+j['style'])))
P
)"
export LD_LIBRARY_PATH=$PWD/sd; time sd/sd-cli --diffusion-model m/z.gguf --llm m/q.gguf --vae m/ae.safetensors --vae-tiling -p "$PROMPT" --cfg-scale 1.0 --steps $STEPS -W $W -H $H --seed $SEED -t 4 -o out/raw.png 2>&1 | tr '\r' '\n' | tail -40
python3 - "$ID" $W $H <<'P'
import sys,torch,numpy as np
from PIL import Image
from transformers import pipeline
n,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
from spandrel import ModelLoader
m=ModelLoader().load_from_file('m/up2.pth').eval(); x=torch.from_numpy(np.array(Image.open('out/raw.png').convert('RGB'))).permute(2,0,1)[None].float()/255
o=torch.zeros(1,3,h*4,w*4); T=256; P=16
with torch.inference_mode():
    for y in range(0,h,T):
        for z in range(0,w,T):
            a,b=max(0,y-P),max(0,z-P); t=m(x[:,:,a:y+T+P,b:z+T+P]); c=t[:,:,(y-a)*4:(y-a+T)*4,(z-b)*4:(z-b+T)*4]; o[:,:,y*4:y*4+c.shape[2],z*4:z*4+c.shape[3]]=c
im=Image.fromarray((o[0].clamp(0,1).permute(1,2,0).numpy()*255).astype('uint8')); k=1920/max(w,h) if h>w else 2304/w; im=im.resize((round(w*k*1.2/8)*8,round(h*k*1.2/8)*8) if h>w else (2304,round(h*k)),Image.LANCZOS); im.save(f'out/{n}.webp',quality=90,method=4)
d=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Small-hf')(im.resize((w,h)))['predicted_depth'].squeeze().float().numpy()
d=(d-d.min())/(d.max()-d.min()); Image.fromarray((d*255).astype('uint8')).resize((w,h),Image.BICUBIC).save(f'out/{n}.depth.webp',quality=92)
P
rm -f out/raw.png out/up.png; ls -la out
