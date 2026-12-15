"""Read-only local preflight. No downloads, network requests or system changes."""
import shutil
import subprocess
import sys


def python_ok():
    return sys.version_info >= (3, 10)


def pillow_ok():
    try:
        from PIL import Image, __version__
        return int(__version__.split('.')[0]) >= 10 and hasattr(Image, 'Resampling')
    except (ImportError, OSError, ValueError):
        return False


def runs(program, *args):
    path = shutil.which(program)
    if not path:
        return False
    try:
        return subprocess.run([path, *args], stdin=subprocess.DEVNULL,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                              timeout=12).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def check():
    return {
        "Python 3.10+": python_ok(),
        "Pillow 10+": pillow_ok(),
        "FFmpeg + libx264": runs("ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                                  "color=size=32x32", "-frames:v", "1", "-c:v",
                                  "libx264", "-f", "null", "-"),
        "ffprobe": runs("ffprobe", "-version"),
    }


def require_media():
    failures = [name for name, ok in check().items() if not ok]
    if failures:
        raise RuntimeError("Eksik / unavailable: " + ", ".join(failures) +
                           ". Windows: setup.cmd | macOS/Linux: sh setup.sh | START.md")


def main():
    print("AVD | Browser brief / Tarayici formu: index.html (no installation)")
    print("Python:", sys.executable)
    results = check()
    for name, ok in results.items():
        print("[OK]" if ok else "[!]", name)
    print("Blender (optional / sadece 3D):", shutil.which("blender") or "not on PATH")
    if not results["Python 3.10+"]:
        print("https://www.python.org/downloads/")
    if not results["Pillow 10+"]:
        print("Use setup.cmd / sh setup.sh or python -m pip install -r requirements.txt in a venv")
    if not (results["FFmpeg + libx264"] and results["ffprobe"]):
        print("Install FFmpeg with libx264 and ffprobe on PATH: https://ffmpeg.org/download.html")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
