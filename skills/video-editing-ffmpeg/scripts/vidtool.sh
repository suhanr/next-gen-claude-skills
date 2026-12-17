#!/usr/bin/env bash
# vidtool.sh: safe, tested ffmpeg recipes for common editing jobs.
#   vidtool.sh info      <in>
#   vidtool.sh trim      <in> <start> <end> <out>        # re-encodes: frame-accurate
#   vidtool.sh vertical  <in> <out>                      # 1080x1920 with blurred background (Shorts/Reels/TikTok)
#   vidtool.sh resize    <in> <width> <out>              # keep aspect, even dimensions
#   vidtool.sh compress  <in> <out> [crf=23]             # H.264 + AAC, web-friendly (faststart)
#   vidtool.sh normalize <in> <out>                      # EBU R128 loudness to -16 LUFS
#   vidtool.sh gif       <in> <out.gif> [fps=12] [width=480]
#   vidtool.sh thumb     <in> <out.jpg> [time=00:00:01]
#   vidtool.sh concat    <out> <in1> <in2> ...           # same codec/size/fps inputs are re-encoded to match
#   vidtool.sh subs      <in> <subs.srt> <out>           # burn subtitles into the picture
#   vidtool.sh audio     <in> <out.mp3>                  # extract audio
#   vidtool.sh mux       <video> <audio> <out>           # replace audio track, keep video untouched
set -euo pipefail
command -v ffmpeg >/dev/null || { echo "error: ffmpeg not found" >&2; exit 1; }
FF=(ffmpeg -hide_banner -loglevel error -y)
cmd="${1:-}"; shift || true
need() { [ "$#" -ge "$N" ] || { sed -n '2,15p' "${BASH_SOURCE[0]}" >&2; exit 2; }; }

case "$cmd" in
  info)
    ffprobe -v error -show_entries format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels \
      -of default=nw=1 "$1" ;;
  trim)
    N=4; need "$@"
    "${FF[@]}" -i "$1" -ss "$2" -to "$3" -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 160k -movflags +faststart "$4" ;;
  vertical)
    N=2; need "$@"
    "${FF[@]}" -i "$1" -filter_complex \
      "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5[bg];[0:v]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p[v]" \
      -map "[v]" -map "0:a?" -c:v libx264 -preset medium -crf 21 -c:a aac -b:a 160k -movflags +faststart "$2" ;;
  resize)
    N=3; need "$@"
    "${FF[@]}" -i "$1" -vf "scale=$2:-2" -c:v libx264 -crf 21 -c:a copy -movflags +faststart "$3" ;;
  compress)
    N=2; need "$@"
    "${FF[@]}" -i "$1" -c:v libx264 -preset slow -crf "${3:-23}" -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$2" ;;
  normalize)
    N=2; need "$@"
    "${FF[@]}" -i "$1" -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k "$2" ;;
  gif)
    N=2; need "$@"
    fps="${3:-12}"; w="${4:-480}"
    "${FF[@]}" -i "$1" -vf "fps=$fps,scale=$w:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5" -loop 0 "$2" ;;
  thumb)
    N=2; need "$@"
    "${FF[@]}" -ss "${3:-00:00:01}" -i "$1" -frames:v 1 -q:v 2 "$2" ;;
  concat)
    N=3; need "$@"
    out="$1"; shift
    args=(); filt=""; i=0
    for f in "$@"; do
      args+=(-i "$f")
      filt+="[$i:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v$i];[$i:a]aresample=48000,aformat=channel_layouts=stereo[a$i];"
      i=$((i+1))
    done
    for ((j=0;j<i;j++)); do filt+="[v$j][a$j]"; done
    filt+="concat=n=$i:v=1:a=1[v][a]"
    "${FF[@]}" "${args[@]}" -filter_complex "$filt" -map "[v]" -map "[a]" -c:v libx264 -crf 21 -c:a aac -movflags +faststart "$out" ;;
  subs)
    N=3; need "$@"
    # subtitles filter needs the path escaped for the filter graph
    esc="${2//\\/\\\\}"; esc="${esc//:/\\:}"; esc="${esc//\'/\\\'}"
    "${FF[@]}" -i "$1" -vf "subtitles='${esc}'" -c:v libx264 -crf 20 -c:a copy -movflags +faststart "$3" ;;
  audio)
    N=2; need "$@"
    "${FF[@]}" -i "$1" -vn -c:a libmp3lame -q:a 2 "$2" ;;
  mux)
    N=3; need "$@"
    "${FF[@]}" -i "$1" -i "$2" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -shortest "$3" ;;
  *) sed -n '2,15p' "${BASH_SOURCE[0]}" >&2; exit 2 ;;
esac
echo "ok: $cmd"
