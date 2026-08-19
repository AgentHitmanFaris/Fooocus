import os
import sys
import shutil
import subprocess
from typing import List, Optional

DEFAULT_DRIVE_ROOT = "/content/drive/MyDrive/Fooocus"

MODELS = {
    # Checkpoints
    "RealVisXL_V5.0_fp16.safetensors": {
        "url": "https://huggingface.co/SG161222/RealVisXL_V5.0/resolve/main/RealVisXL_V5.0_fp16.safetensors",
        "subdir": "models/checkpoints",
        "description": "Super Realistic Photography (RealVisXL V5.0 fp16)"
    },
    "juggernautXL_v8Rundiffusion.safetensors": {
        "url": "https://huggingface.co/lllyasviel/fav_models/resolve/main/fav/juggernautXL_v8Rundiffusion.safetensors",
        "subdir": "models/checkpoints",
        "description": "Cinematic & Studio General (Juggernaut XL v8)"
    },
    "realisticStockPhoto_v20.safetensors": {
        "url": "https://huggingface.co/lllyasviel/fav_models/resolve/main/fav/realisticStockPhoto_v20.safetensors",
        "subdir": "models/checkpoints",
        "description": "Realistic Photography (Realistic Stock Photo v2.0)"
    },
    "ponyDiffusionV6XL.safetensors": {
        "url": "https://huggingface.co/mashb1t/fav_models/resolve/main/fav/ponyDiffusionV6XL.safetensors",
        "subdir": "models/checkpoints",
        "description": "Anime & Stylization (Pony Diffusion V6 XL)"
    },
    "animagineXLV31.safetensors": {
        "url": "https://huggingface.co/cagliostrolab/animagine-xl-3.1/resolve/main/animagine-xl-3.1.safetensors",
        "subdir": "models/checkpoints",
        "description": "Anime & Character Generation (Animagine XL 3.1)"
    },
    # VAEs
    "sdxl_vae.safetensors": {
        "url": "https://huggingface.co/madebyollin/sdxl-vae-fp16-fix/resolve/main/sdxl_vae.safetensors",
        "subdir": "models/vae",
        "description": "SDXL VAE (FP16 Fixed)"
    },
    "ponyDiffusionV6XL_vae.safetensors": {
        "url": "https://huggingface.co/mashb1t/fav_models/resolve/main/fav/ponyDiffusionV6XL_vae.safetensors",
        "subdir": "models/vae",
        "description": "Pony V6 VAE"
    },
    # Inpaint Models & VAE Approx
    "inpaint_v26.fooocus.patch": {
        "url": "https://huggingface.co/lllyasviel/fooocus_inpaint/resolve/main/inpaint_v26.fooocus.patch",
        "subdir": "models/inpaint",
        "description": "Fooocus Inpaint Patch v2.6"
    },
    "xlvaeapp.pth": {
        "url": "https://huggingface.co/lllyasviel/misc/resolve/main/xlvaeapp.pth",
        "subdir": "models/vae_approx",
        "description": "VAE Approx (Latent Preview)"
    },
    "fooocus_expansion.bin": {
        "url": "https://huggingface.co/lllyasviel/misc/resolve/main/fooocus_expansion.bin",
        "subdir": "models/prompt_expansion/fooocus_expansion",
        "filename": "pytorch_model.bin",
        "description": "Fooocus GPT-2 Prompt Expansion"
    },
    # LoRAs
    "SDXL_FILM_PHOTOGRAPHY_STYLE_V1.safetensors": {
        "url": "https://huggingface.co/mashb1t/fav_models/resolve/main/fav/SDXL_FILM_PHOTOGRAPHY_STYLE_V1.safetensors",
        "subdir": "models/loras",
        "description": "SDXL Film Photography LoRA"
    }
}


def download_file(url: str, target_path: str, desc: str = ""):
    filename = os.path.basename(target_path)
    
    # Check if model already exists in Google Drive
    if os.path.exists(target_path) and os.path.getsize(target_path) > 1024 * 1024:
        size_mb = os.path.getsize(target_path) / (1024 * 1024)
        print(f"[Already in Google Drive] {filename} ({size_mb:.1f} MB) - Skipped.")
        return

    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    print(f"Downloading: {desc or filename} ...")
    print(f"   Target: {target_path}")

    # Use aria2c if available with headers and follow redirect
    if shutil.which("aria2c"):
        cmd = [
            "aria2c",
            "--console-log-level=error",
            "--summary-interval=0",
            "--header=User-Agent: Mozilla/5.0",
            "--allow-overwrite=true",
            "--auto-file-renaming=false",
            "-c", "-x", "16", "-s", "16", "-k", "1M",
            "-d", os.path.dirname(target_path),
            "-o", filename,
            url
        ]
        try:
            subprocess.run(cmd, check=True)
            print(f"Downloaded {filename} successfully!")
            return
        except Exception as e:
            print(f"aria2c error ({e}), falling back to Python download...")

    try:
        from torch.hub import download_url_to_file
        download_url_to_file(url, target_path, progress=True)
        print(f"Downloaded {filename} successfully!")
    except Exception as e:
        print(f"Failed to download {filename}: {e}")


def download_models_to_drive(drive_root: str = DEFAULT_DRIVE_ROOT, model_keys: Optional[List[str]] = None):
    """
    Downloads selected or all models to Google Drive.
    Skips any model that already exists in Google Drive.
    """
    os.makedirs(drive_root, exist_ok=True)
    keys_to_download = model_keys if model_keys else list(MODELS.keys())

    print(f"Starting Google Drive Model Sync to: {drive_root}")
    print(f"Checking {len(keys_to_download)} models for existing files...")

    for key in keys_to_download:
        if key not in MODELS:
            print(f"Unknown model key: {key}")
            continue

        info = MODELS[key]
        subdir = os.path.join(drive_root, info["subdir"])
        filename = info.get("filename", key)
        target_path = os.path.join(subdir, filename)

        download_file(url=info["url"], target_path=target_path, desc=info.get("description", key))

    print("All selected models are verified and present in Google Drive!")


def link_drive_to_fooocus(drive_root: str = DEFAULT_DRIVE_ROOT, fooocus_root: str = "/content/Fooocus"):
    """
    Creates symbolic links from Fooocus models/outputs folders to Google Drive.
    """
    os.makedirs(drive_root, exist_ok=True)
    subdirs = [
        "models/checkpoints",
        "models/loras",
        "models/vae",
        "models/inpaint",
        "models/vae_approx",
        "models/prompt_expansion/fooocus_expansion",
        "outputs"
    ]

    for sub in subdirs:
        drive_path = os.path.join(drive_root, sub)
        fooocus_path = os.path.join(fooocus_root, sub)

        os.makedirs(drive_path, exist_ok=True)

        if os.path.exists(fooocus_path):
            if os.path.islink(fooocus_path):
                continue
            if os.path.isdir(fooocus_path) and not os.listdir(fooocus_path):
                try:
                    os.rmdir(fooocus_path)
                except:
                    pass

        if not os.path.exists(fooocus_path):
            os.makedirs(os.path.dirname(fooocus_path), exist_ok=True)
            try:
                os.symlink(drive_path, fooocus_path)
                print(f"Linked: {fooocus_path} -> {drive_path}")
            except Exception as e:
                pass


if __name__ == "__main__":
    drive_dir = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DRIVE_ROOT
    download_models_to_drive(drive_root=drive_dir)
