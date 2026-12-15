#!/bin/sh
set -eu
cd "$(dirname "$0")"
echo 'Only need a brief? Open index.html / Sadece prompt icin index.html yeterli.'
if [ ! -x .venv/bin/python ]; then
  if ! python3 -c 'import sys;sys.exit(sys.version_info < (3,10))' 2>/dev/null; then
    echo 'Python 3.10+ required / gerekli: https://www.python.org/downloads/'
    exit 1
  fi
  printf 'Create local .venv? Yerel .venv olusturulsun mu? [y/N] '
  read -r answer
  case "$answer" in y|Y) python3 -m venv .venv || { echo 'Check python3-venv / START.md'; exit 1; };; *) exit 1;; esac
fi
py=.venv/bin/python
"$py" -c 'import doctor,sys;sys.exit(not doctor.python_ok())' || { echo 'Check .venv: Python 3.10+'; exit 1; }
if ! "$py" -c 'import doctor,sys;sys.exit(not doctor.pillow_ok())'; then
  printf 'Install Pillow in .venv? Pillow kurulsun mu? [y/N] '
  read -r answer
  case "$answer" in y|Y) "$py" -m pip install -r requirements.txt;; *) exit 1;; esac
fi
if ! "$py" doctor.py; then
  echo 'FFmpeg: macOS (Homebrew): brew install ffmpeg | Debian/Ubuntu: sudo apt install ffmpeg'
  exit 1
fi
echo 'READY / HAZIR: .venv/bin/python avd.py'
echo 'Blender optional / 3D icin: https://www.blender.org/download/'
