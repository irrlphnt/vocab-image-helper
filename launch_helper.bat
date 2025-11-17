@echo off
echo ========================================
echo Vocabulary Image Helper
echo ========================================
echo.
echo Starting local image generation server...
echo.

python -m vocab_image_helper.server --port 7860

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to start server.
    echo Make sure you have installed the requirements:
    echo   pip install -r requirements.txt
    echo.
    pause
)

