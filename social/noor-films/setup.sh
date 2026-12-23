#!/bin/bash
# setup.sh [pip packages]: what a film runner needs, without apt (its mirrors hang for minutes some days): ffmpeg from the imageio-ffmpeg wheel (no ffprobe), Python packages from PyPI.
set -e
pip install -q --break-system-packages imageio-ffmpeg "$@"
command -v ffmpeg > /dev/null || sudo ln -sf "$(python3 -c 'import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg
ffmpeg -version | head -1
