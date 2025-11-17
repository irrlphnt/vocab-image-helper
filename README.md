# Vocabulary Image Helper

A standalone local text-to-image generation service for the [Vocabulary Deck Generator](https://github.com/yourusername/powerpoint-generator). This helper app provides offline image generation using Stable Diffusion, eliminating the need for external API services.

## Features

- 🎨 **Local Image Generation**: Generate images entirely on your machine using Stable Diffusion
- 🔒 **Privacy**: Images never leave your computer
- 💰 **No API Costs**: Free unlimited generation after initial setup
- ⚡ **GPU Acceleration**: Automatically uses CUDA if available
- 🔌 **Compatible API**: Works as a drop-in replacement for AUTOMATIC1111 WebUI
- 🚀 **Easy Setup**: Simple installation and launch process

## Requirements

- **Python 3.8+**
- **4-8GB RAM** (8GB+ recommended)
- **4-7GB disk space** for model download
- **NVIDIA GPU** (optional, but recommended for faster generation)
  - 6GB+ VRAM recommended
  - Works on CPU but much slower (30-60 seconds per image)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/vocab-image-helper.git
cd vocab-image-helper
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: The first installation may take several minutes as it downloads PyTorch and other large dependencies.

### 3. Verify Installation

```bash
python -m vocab_image_helper.server --help
```

## Quick Start

### Windows

Double-click `launch_helper.bat` or run:

```bash
python -m vocab_image_helper.server
```

### Linux/Mac

```bash
chmod +x launch_helper.sh
./launch_helper.sh
```

Or directly:

```bash
python -m vocab_image_helper.server
```

The server will start on `http://127.0.0.1:7860` by default.

## Usage

### Starting the Server

The helper runs as a local HTTP server that the Vocabulary Deck Generator can connect to.

**Basic usage:**
```bash
python -m vocab_image_helper.server
```

**Custom port:**
```bash
python -m vocab_image_helper.server --port 8080
```

**Custom model:**
```bash
python -m vocab_image_helper.server --model stabilityai/stable-diffusion-2-1
```

**All options:**
```bash
python -m vocab_image_helper.server --help
```

### Using with Vocabulary Deck Generator

1. Start the helper app (see above)
2. Open Vocabulary Deck Generator
3. Select "local" as the image service
4. Enter endpoint URL: `http://127.0.0.1:7860` (or your custom port)
5. Generate your vocabulary deck!

The helper app must be running before you generate images in the Vocabulary Deck Generator.

## Available Models

The helper supports any Stable Diffusion model from Hugging Face. Popular options:

- **`runwayml/stable-diffusion-v1-5`** (default)
  - Size: ~4GB
  - Quality: Good
  - Speed: Fast
  - Best for: Most users

- **`stabilityai/stable-diffusion-2-1`**
  - Size: ~5GB
  - Quality: Better
  - Speed: Medium
  - Best for: Higher quality needs

- **`stabilityai/sdxl-turbo`**
  - Size: ~7GB
  - Quality: High
  - Speed: Slower
  - Best for: Maximum quality

To use a different model, specify it when starting the server:

```bash
python -m vocab_image_helper.server --model stabilityai/stable-diffusion-2-1
```

**Note**: Models are downloaded automatically on first use. This can take 10-30 minutes depending on your internet connection.

## API Endpoints

The helper provides a REST API compatible with AUTOMATIC1111 WebUI:

### `POST /sdapi/v1/txt2img`

Generate an image from a text prompt.

**Request:**
```json
{
  "prompt": "a clear image of a dog",
  "steps": 20,
  "cfg_scale": 7.5,
  "width": 512,
  "height": 512
}
```

**Response:**
```json
{
  "images": ["base64_encoded_image_data"]
}
```

### `GET /health`

Check if the server is running and ready.

**Response:**
```json
{
  "status": "ok",
  "generator_loaded": true,
  "device": "cuda"
}
```

### `GET /`

Get server information.

## Performance

### GPU (NVIDIA)

- **First image**: ~30-60 seconds (model loading)
- **Subsequent images**: ~5-10 seconds each
- **VRAM usage**: ~4-6GB

### CPU Only

- **First image**: ~60-120 seconds (model loading)
- **Subsequent images**: ~30-60 seconds each
- **RAM usage**: ~6-8GB

**Tip**: GPU acceleration makes a huge difference. If you have an NVIDIA GPU, make sure CUDA is properly installed.

## Troubleshooting

### "CUDA out of memory"

If you get CUDA out of memory errors:

1. Use a smaller model (e.g., `runwayml/stable-diffusion-v1-5`)
2. Reduce image dimensions in requests
3. Close other GPU-intensive applications

### "Model download failed"

- Check your internet connection
- Ensure you have enough disk space (4-7GB)
- Try again - downloads can be interrupted

### "Server won't start"

- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check that port 7860 is not in use by another application
- Try a different port: `--port 8080`

### "Generation is very slow"

- If using CPU, this is normal (30-60 seconds per image)
- For faster generation, use a GPU
- Reduce `steps` parameter (default: 20, try 15)

### "Connection refused" in Vocabulary Deck Generator

- Make sure the helper app is running
- Check the endpoint URL matches (default: `http://127.0.0.1:7860`)
- Verify the server started successfully (check console output)

## Development

### Project Structure

```
vocab-image-helper/
├── src/
│   └── vocab_image_helper/
│       ├── __init__.py
│       ├── generator.py      # Image generation logic
│       ├── server.py         # HTTP server
│       └── cli.py            # CLI entry point
├── requirements.txt
├── setup.py
├── README.md
└── launch_helper.bat/sh
```

### Running Tests

```bash
# Install test dependencies
pip install pytest

# Run tests
pytest
```

### Building for Distribution

```bash
pip install build
python -m build
```

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions:

- **Vocabulary Deck Generator**: [Main Repository](https://github.com/yourusername/powerpoint-generator)
- **Image Helper Issues**: [This Repository's Issues](https://github.com/yourusername/vocab-image-helper/issues)

## Acknowledgments

- Built with [Hugging Face Diffusers](https://github.com/huggingface/diffusers)
- Uses [Stable Diffusion](https://stability.ai/stable-diffusion) models
- API compatible with [AUTOMATIC1111 WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui)

