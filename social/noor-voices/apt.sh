#!/bin/bash
# apt.sh <package>...: install packages on a GitHub runner and be sure they are there (22 Dec 2026: slow mirrors, then a
# stopped apt-get that kept the lock, broke runs in every batch). The timeout sits inside sudo, so it stops apt-get itself.
# ffmpeg has a second source: the static build inside the imageio-ffmpeg wheel (no ffprobe in it).
bin() { [ "$1" = imagemagick ] && echo convert || echo "$1"; }
ok() { for p in "$@"; do case $p in python3-*) dpkg -s "$p" > /dev/null 2>&1 || return 1; continue;; esac; command -v "$(bin "$p")" > /dev/null || return 1; done; }
O="-o DPkg::Lock::Timeout=60 -o Acquire::Retries=3 -o Acquire::http::Timeout=20 -o Dpkg::Use-Pty=0"
export DEBIAN_FRONTEND=noninteractive NEEDRESTART_MODE=a
for k in 1 2 3; do
  ok "$@" && break
  sudo timeout -k 10 120 apt-get $O update -qq
  sudo -E timeout -k 10 200 apt-get $O install -y -qq --no-install-recommends "$@" > /dev/null && break
  sudo timeout -k 10 60 dpkg --configure -a; sleep $((k * 10))
done
if ! command -v ffmpeg > /dev/null && [[ " $* " == *" ffmpeg "* ]]; then
  echo "apt gave no ffmpeg: using the static build from PyPI"
  pip install -q --break-system-packages imageio-ffmpeg 2> /dev/null || pip install -q imageio-ffmpeg
  sudo ln -sf "$(python3 -c 'import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg
fi
ok "$@" || { echo "MISSING after three tries: $*"; exit 1; }
