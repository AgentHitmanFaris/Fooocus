<div align=center>
<img src="https://github.com/AgentHitmanFaris/Fooocus/assets/19834515/483fb86d-c9a2-4c20-997c-46dafc124f25">
</div>

# Fooocus (Google Colab Edition: T4 GPU & TPU v5e)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgentHitmanFaris/Fooocus/blob/main/fooocus_colab.ipynb)

Fooocus is an image generating software based on [Gradio](https://www.gradio.app/) and Stable Diffusion XL (SDXL).

This edition is streamlined exclusively for **Google Colab**, featuring:
- Support for both **Nvidia T4 GPU** (free tier) and **TPU v5e** (high throughput hardware acceleration).
- **Interactive Google Drive Model Downloader**: Download models (RealVisXL, Juggernaut XL, Pony V6, etc.) once to Google Drive with automatic skip-existing checks so you **never need to re-download again**.
- **Super Realistic Preset**: Pre-configured with **RealVisXL V5.0** for hyper-realistic photography with natural skin textures and authentic lighting.

---

## 🚀 Quick Start on Google Colab

Open [`fooocus_colab.ipynb`](fooocus_colab.ipynb) in Google Colab:

| Notebook | Link | Hardware Supported |
| --- | --- | --- |
| **Fooocus Colab Runner** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AgentHitmanFaris/Fooocus/blob/main/fooocus_colab.ipynb) | **Nvidia T4 GPU** & **TPU v5e** |

### 1. Select Accelerator in Colab
Go to `Runtime` -> `Change runtime type` -> select either:
- **T4 GPU** (Recommended for standard free Colab runs)
- **TPU v5e** (High performance matrix processing)

### 2. Persistent Storage with Google Drive (Recommended)
Mount your Google Drive to save models and outputs permanently:
```python
# 1. Mount Drive & Run Interactive Model Downloader
from google.colab import drive
drive.mount('/content/drive')

!pip install -q pygit2==1.15.1 ipywidgets aria2
%cd /content
!git clone https://github.com/AgentHitmanFaris/Fooocus.git
%cd /content/Fooocus

# Download desired models to Drive (already downloaded models are automatically skipped!)
from download_to_drive import MODELS, download_models_to_drive, link_drive_to_fooocus
```

```python
# 2. Launch Fooocus using Drive models
%cd /content/Fooocus
from download_to_drive import link_drive_to_fooocus
link_drive_to_fooocus()

!python entry_with_update.py --share --always-high-vram --preset super_realistic
```

### 3. Direct Launch on Nvidia T4 GPU
```bash
!pip install pygit2==1.15.1
%cd /content
!git clone https://github.com/AgentHitmanFaris/Fooocus.git
%cd /content/Fooocus
!python entry_with_update.py --share --always-high-vram
```

### 4. Direct Launch on TPU v5e
```bash
!pip install pygit2==1.15.1
%cd /content
!git clone https://github.com/AgentHitmanFaris/Fooocus.git
%cd /content/Fooocus
!python entry_with_update.py --share
```

### 5. Launch with Specialized Presets
- **Super Realistic Edition (RealVisXL V5.0)**:
  ```bash
  !python entry_with_update.py --share --always-high-vram --preset super_realistic
  ```
- **Anime Edition**:
  ```bash
  !python entry_with_update.py --share --always-high-vram --preset anime
  ```
- **Realistic Edition**:
  ```bash
  !python entry_with_update.py --share --always-high-vram --preset realistic
  ```

---

# Features

Below is a quick comparison with Midjourney:

| Midjourney | Fooocus |
| - | - |
| High-quality text-to-image without needing prompt engineering. | High-quality text-to-image without needing prompt engineering. Fooocus has an offline GPT-2 based prompt processing engine and sampling improvements so that results are beautiful out of the box. |
| V1 V2 V3 V4 | Input Image -> Upscale or Variation -> Vary (Subtle) / Vary (Strong) |
| U1 U2 U3 U4 | Input Image -> Upscale or Variation -> Upscale (1.5x) / Upscale (2x) |
| Inpaint / Up / Down / Left / Right (Pan) | Input Image -> Inpaint or Outpaint -> Inpaint / Up / Down / Left / Right |
| Image Prompt | Input Image -> Image Prompt (Fooocus custom image prompt algorithm) |
| --style | Advanced -> Style |
| --stylize | Advanced -> Advanced -> Guidance |
| --niji | Presets: Default, Anime, Realistic, Super Realistic editions. Support SDXL models on Civitai |
| --quality | Advanced -> Quality |
| --repeat | Advanced -> Image Number |
| Multi Prompts (::) | Just use multiple lines of prompts |
| Prompt Weights | You can use `(happy:1.5)` or `(embedding:file_name:1.1)` |
| --no | Advanced -> Negative Prompt |
| --ar | Advanced -> Aspect Ratios |
| InsightFace | Input Image -> Image Prompt -> Advanced -> FaceSwap |
| Describe | Input Image -> Describe |

---

## Default Models

Fooocus automatically downloads necessary models on first run:

| Task | Preset Flag | Main Model | Refiner | Config |
| --- | --- | --- | --- | --- |
| Super Realistic | `--preset super_realistic` | RealVisXL_V5.0 | not used | [presets/super_realistic.json](presets/super_realistic.json) |
| General | *(default)* | juggernautXL_v8Rundiffusion | not used | [presets/default.json](presets/default.json) |
| Realistic | `--preset realistic` | realisticStockPhoto_v20 | not used | [presets/realistic.json](presets/realistic.json) |
| Anime | `--preset anime` | animaPencilXL_v500 | not used | [presets/anime.json](presets/anime.json) |

---

## UI Access and Authentication

Fooocus exposes its UI via Gradio share on Google Colab:
- Gradio Share endpoint: `--share` (creates a secure `.gradio.live` tunnel).
- Basic Authentication: create `auth.json` in the main directory with `[{"user": "admin", "pass": "password"}]` (see [auth-example.json](./auth-example.json)).

---

## Inline Prompt Features

### Wildcards
Example prompt: `__color__ flower`
Selects a random wildcard from `wildcards/color.txt`. Wildcards can be nested and combined.

### Array Processing
Example prompt: `[[red, green, blue]] flower`
Generates a separate image for each element in the array.

### Inline LoRAs
Example prompt: `flower <lora:sunflowers:1.2>`
Applies a LoRA to the prompt directly from `models/loras`.

---

## Command Line Arguments

```
entry_with_update.py  [-h] [--share] [--preset PRESET]
                      [--disable-preset-selection]
                      [--output-path OUTPUT_PATH]
                      [--temp-path TEMP_PATH] [--cache-path CACHE_PATH]
                      [--always-high-vram]
                      [--language LANGUAGE] [--theme THEME]
                      [--disable-image-log] [--disable-analytics]
                      [--disable-metadata] [--disable-preset-download]
                      [--disable-enhance-output-sorting]
                      [--enable-auto-describe-image]
                      [--always-download-new-model]
```

---

## Localization & Translation

Translate the UI by specifying `--language <name>` matching a file in the `language/` directory (e.g. `language/example.json`).

---

## Thanks & Credits

- [mashb1t](https://github.com/mashb1t) for extensive maintenance and updates.
- [camenduru](https://github.com/camenduru) for the initial Colab template.
- [twri](https://github.com/twri), [3Diva](https://github.com/3Diva), and [Marc K3nt3L](https://github.com/K3nt3L) for SDXL styles.
- Built on top of [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) and [ComfyUI](https://github.com/comfyanonymous/ComfyUI).
- [daswer123](https://github.com/daswer123) for Canvas Zoom.
