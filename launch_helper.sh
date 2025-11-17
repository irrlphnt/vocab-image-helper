#!/bin/bash

echo "========================================"
echo "Vocabulary Image Helper"
echo "========================================"
echo ""
echo "Starting local image generation server..."
echo ""

python -m vocab_image_helper.server --port 7860

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Failed to start server."
    echo "Make sure you have installed the requirements:"
    echo "  pip install -r requirements.txt"
    echo ""
    exit 1
fi

