"""HTTP server for local image generation."""

import argparse
import base64
from io import BytesIO
from flask import Flask, request, jsonify
from flask_cors import CORS
from vocab_image_helper.generator import LocalImageGenerator

app = Flask(__name__)
CORS(app)  # Enable CORS for local development

# Global generator instance
generator = None


def init_generator(model_id: str = "runwayml/stable-diffusion-v1-5"):
    """Initialize the image generator.
    
    Args:
        model_id: Hugging Face model identifier
    """
    global generator
    if generator is None:
        generator = LocalImageGenerator(model_id=model_id)
    return generator


@app.route('/sdapi/v1/txt2img', methods=['POST'])
def generate_image():
    """Generate an image from text prompt.
    
    This endpoint is compatible with AUTOMATIC1111 WebUI API format,
    making it a drop-in replacement for local Stable Diffusion servers.
    
    Request body:
        {
            "prompt": "text description",
            "steps": 20,
            "cfg_scale": 7.5,
            "width": 512,
            "height": 512,
            "sampler_name": "Euler a"  # (ignored, but accepted for compatibility)
        }
    
    Response:
        {
            "images": ["base64_encoded_image_data"]
        }
    """
    if generator is None:
        return jsonify({"error": "Generator not initialized"}), 500
    
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        prompt = data.get('prompt', '')
        if not prompt:
            return jsonify({"error": "Prompt is required"}), 400
        
        steps = data.get('steps', 20)
        cfg_scale = data.get('cfg_scale', 7.5)
        width = data.get('width', 512)
        height = data.get('height', 512)
        
        # Validate dimensions
        if width < 64 or width > 1024 or height < 64 or height > 1024:
            return jsonify({"error": "Width and height must be between 64 and 1024"}), 400
        
        # Generate image
        image = generator.generate(
            prompt=prompt,
            steps=min(steps, 50),  # Cap at 50 for safety
            guidance_scale=cfg_scale,
            width=width,
            height=height
        )
        
        # Convert to base64
        buffer = BytesIO()
        image.save(buffer, format='PNG')
        image_bytes = buffer.getvalue()
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')
        
        return jsonify({"images": [image_b64]})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint.
    
    Returns:
        {
            "status": "ok",
            "generator_loaded": true/false,
            "device": "cuda" or "cpu"
        }
    """
    device = "cuda" if generator and hasattr(generator, 'device') else "unknown"
    return jsonify({
        "status": "ok",
        "generator_loaded": generator is not None,
        "device": generator.device if generator else "unknown"
    })


@app.route('/', methods=['GET'])
def index():
    """Root endpoint with API information."""
    return jsonify({
        "service": "Vocabulary Image Helper",
        "version": "1.0.0",
        "endpoints": {
            "POST /sdapi/v1/txt2img": "Generate image from text prompt",
            "GET /health": "Health check"
        },
        "status": "running"
    })


def main():
    """Main entry point for the server."""
    parser = argparse.ArgumentParser(
        description="Vocabulary Image Helper - Local text-to-image generation service"
    )
    parser.add_argument(
        '--port',
        type=int,
        default=7860,
        help='Port to run the server on (default: 7860)'
    )
    parser.add_argument(
        '--host',
        default='127.0.0.1',
        help='Host to bind to (default: 127.0.0.1)'
    )
    parser.add_argument(
        '--model',
        default='runwayml/stable-diffusion-v1-5',
        help='Hugging Face model ID (default: runwayml/stable-diffusion-v1-5)'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug mode'
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Vocabulary Image Helper")
    print("=" * 60)
    print(f"Initializing image generator with model: {args.model}")
    print()
    
    try:
        gen = init_generator(args.model)
        print(f"Device: {'CUDA (GPU)' if gen.device == 'cuda' else 'CPU'}")
        print()
    except Exception as e:
        print(f"ERROR: Failed to initialize generator: {e}")
        return 1
    
    print(f"Starting server on http://{args.host}:{args.port}")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    try:
        app.run(
            host=args.host,
            port=args.port,
            threaded=True,
            debug=args.debug
        )
    except KeyboardInterrupt:
        print("\nShutting down server...")
        return 0


if __name__ == '__main__':
    exit(main())

