"""Setup script for Vocabulary Image Helper."""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="vocab-image-helper",
    version="1.0.0",
    description="Local text-to-image generation service for Vocabulary Deck Generator",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Vocabulary Deck Generator Team",
    url="https://github.com/yourusername/vocab-image-helper",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "flask>=2.3.0",
        "flask-cors>=4.0.0",
        "diffusers>=0.21.0",
        "torch>=2.0.0",
        "accelerate>=0.20.0",
        "transformers>=4.30.0",
        "pillow>=9.0.0",
    ],
    entry_points={
        "console_scripts": [
            "vocab-image-helper=vocab_image_helper.server:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Education",
        "Topic :: Multimedia :: Graphics",
    ],
)

