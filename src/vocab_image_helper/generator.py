"""Local image generator using Hugging Face diffusers."""

import torch
from PIL import Image
from typing import Optional
import warnings

# Suppress warnings from diffusers
warnings.filterwarnings("ignore", category=UserWarning)


class LocalImageGenerator:
    """Local Stable Diffusion generator using Hugging Face diffusers.
    
    This class wraps the diffusers library to provide a simple interface
    for generating images from text prompts. It automatically handles
    device selection (CUDA if available, otherwise CPU) and model loading.
    """
    
    def __init__(self, model_id: str = "runwayml/stable-diffusion-v1-5"):
        """Initialize the local image generator.
        
        Args:
            model_id: Hugging Face model identifier. Default is Stable Diffusion v1.5.
                     Other options:
                     - "stabilityai/stable-diffusion-2-1" (better quality, larger)
                     - "stabilityai/sdxl-turbo" (faster, lower quality)
        """
        try:
            from diffusers import StableDiffusionPipeline
        except ImportError:
            raise ImportError(
                "diffusers is required. Install with: pip install diffusers torch accelerate"
            )
        
        self.model_id = model_id
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.pipeline = None
        self._load_model()
    
    def _load_model(self):
        """Load the Stable Diffusion model.
        
        This is called during initialization. The model will be downloaded
        from Hugging Face on first use (can be several GB).
        """
        from diffusers import StableDiffusionPipeline
        
        print(f"Loading model '{self.model_id}' on {self.device}...")
        print("(This may take a few minutes on first use - model will be downloaded)")
        
        try:
            self.pipeline = StableDiffusionPipeline.from_pretrained(
                self.model_id,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                safety_checker=None,  # Disable for faster generation
                requires_safety_checker=False
            )
            self.pipeline = self.pipeline.to(self.device)
            
            # Optimize for speed if using CUDA
            if self.device == "cuda":
                self.pipeline.enable_attention_slicing()
                try:
                    self.pipeline.enable_xformers_memory_efficient_attention()
                except Exception:
                    # xformers not available, that's okay
                    pass
            
            print("Model loaded successfully!")
            
        except Exception as e:
            raise RuntimeError(
                f"Failed to load model '{self.model_id}': {e}\n"
                "Make sure you have enough disk space (4-7GB) and a stable internet connection."
            )
    
    def generate(
        self,
        prompt: str,
        steps: int = 20,
        guidance_scale: float = 7.5,
        width: int = 512,
        height: int = 512,
        negative_prompt: Optional[str] = None
    ) -> Image.Image:
        """Generate an image from a text prompt.
        
        Args:
            prompt: Text description of the image to generate
            steps: Number of inference steps (more = better quality but slower, default: 20)
            guidance_scale: How closely to follow the prompt (default: 7.5)
            width: Image width in pixels (default: 512)
            height: Image height in pixels (default: 512)
            negative_prompt: What to avoid in the image (default: includes "text, letters, words")
        
        Returns:
            PIL Image object
        """
        if self.pipeline is None:
            raise RuntimeError("Model not loaded. Call _load_model() first.")
        
        if negative_prompt is None:
            negative_prompt = "text, letters, words, writing, labels, signs, captions, typography"
        
        try:
            image = self.pipeline(
                prompt=prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=steps,
                guidance_scale=guidance_scale,
                width=width,
                height=height,
            ).images[0]
            
            return image
            
        except Exception as e:
            raise RuntimeError(f"Failed to generate image: {e}")

