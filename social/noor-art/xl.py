"""Paint pictures with DreamShaper XL Lightning (SDXL Lightning licence OpenRAIL++, commercial use allowed) on a CPU runner, enlarge them and estimate depth.
Usage: python3 xl.py <job.json> <out dir> <id> [id ...]"""
import json, os, sys, time, gc, urllib.request
import numpy as np, torch
from PIL import Image
from diffusers import StableDiffusionXLPipeline, DPMSolverMultistepScheduler
J = json.load(open(sys.argv[1])); out = sys.argv[2]; ids = sys.argv[3:]; os.makedirs(out, exist_ok=True); torch.set_num_threads(os.cpu_count()); T0 = time.time()
log = lambda *a: print(f'{time.time() - T0:6.0f}s', *a, flush=True)
print(open('/proc/cpuinfo').read().split('model name')[1].split('\n')[0], 'avx512_bf16' in open('/proc/cpuinfo').read(), torch.__version__)
P = StableDiffusionXLPipeline.from_pretrained(J.get('model', 'Lykon/dreamshaper-xl-lightning'), torch_dtype=torch.float32, variant=J.get('variant', 'fp16'), use_safetensors=True, low_cpu_mem_usage=True)
P.scheduler = DPMSolverMultistepScheduler.from_config(P.scheduler.config, algorithm_type='sde-dpmsolver++', use_karras_sigmas=True); log('loaded')
NEG = J.get('neg', 'person, people, man, woman, child, face, figure, statue, silhouette, angel, wings, cross, church, star of david, text, letters, watermark, signature, logo, blurry, muddy, dull, low quality, frame, border')
E = {}
with torch.inference_mode():
    for i in ids: E[i] = P.encode_prompt(J['style'] + ' ' + J['items'][i]['p'], negative_prompt=J['items'][i].get('neg', '') + NEG, device='cpu', num_images_per_prompt=1, do_classifier_free_guidance=True)
P.text_encoder = P.text_encoder_2 = None; gc.collect(); P.vae.enable_tiling(); log('prompts')
raw = {}
for i in ids:
    it = J['items'][i]; w, h = it.get('size') or J['size']; a = E[i]
    with torch.inference_mode(): im = P(prompt_embeds=a[0], negative_prompt_embeds=a[1], pooled_prompt_embeds=a[2], negative_pooled_prompt_embeds=a[3], width=w, height=h, num_inference_steps=it.get('steps', J.get('steps', 5)), guidance_scale=J.get('cfg', 2.), generator=torch.Generator().manual_seed(it.get('seed', 7)), callback_on_step_end=lambda p, s, t, k: (log(i, 'step', s), k)[1], output_type='latent').images
    raw[i] = im
P.unet = None; gc.collect()  # the painter and the decoder do not fit in 16 GB together
with torch.inference_mode():
    for i in ids: im = P.vae.decode(raw[i] / P.vae.config.scaling_factor, return_dict=False)[0]; raw[i] = P.image_processor.postprocess(im)[0]; log(i, 'painted')
del P; gc.collect()
from spandrel import ModelLoader
from transformers import pipeline
if not os.path.exists('up.pth'): urllib.request.urlretrieve('https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth', 'up.pth')
m = ModelLoader().load_from_file('up.pth').eval(); D = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf')
for i, im in raw.items():
    w, h = im.size; x = torch.from_numpy(np.array(im.convert('RGB'))).permute(2, 0, 1)[None].float() / 255; o = np.zeros((h * 4, w * 4, 3), np.uint8); T, Q = 256, 16
    with torch.inference_mode():
        for y in range(0, h, T):
            for z in range(0, w, T):
                a, b = max(0, y - Q), max(0, z - Q); c = m(x[:, :, a:y + T + Q, b:z + T + Q])[:, :, (y - a) * 4:(y - a + T) * 4, (z - b) * 4:(z - b + T) * 4]; c = (c[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).astype(np.uint8); o[y * 4:y * 4 + c.shape[0], z * 4:z * 4 + c.shape[1]] = c
    k = 2304 / max(w, h); Image.fromarray(o).resize((round(w * k), round(h * k)), Image.LANCZOS).save(f'{out}/{i}.webp', quality=90, method=4)
    d = D(im)['predicted_depth'].squeeze().float().numpy(); d = (d - d.min()) / (d.max() - d.min()); Image.fromarray((d * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).save(f'{out}/{i}.depth.webp', quality=92); log(i, 'done')
