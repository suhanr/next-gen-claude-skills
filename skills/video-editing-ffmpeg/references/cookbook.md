# ffmpeg cookbook

## Contents
- Cutting and joining
- Speed and time
- Crop, rotate, overlay
- Audio
- Screen recordings
- Batch and automation
- Diagnostics

## Cutting and joining
```bash
# Fast, lossless cut (keyframe-aligned)
ffmpeg -ss 00:01:00 -to 00:01:30 -i in.mp4 -c copy cut.mp4
# Join identical-codec files without re-encoding
printf "file 'a.mp4'\nfile 'b.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
# Remove a middle section: cut two parts then concat the parts
# Crossfade two clips (1 s)
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0][1]xfade=transition=fade:duration=1:offset=4,format=yuv420p" out.mp4
```

## Speed and time
```bash
# 2x speed (video + audio)
ffmpeg -i in.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" fast.mp4
# 0.5x slow motion, video only
ffmpeg -i in.mp4 -vf "setpts=2.0*PTS" -an slow.mp4
# Reverse
ffmpeg -i in.mp4 -vf reverse -af areverse rev.mp4
# Freeze first frame for 2 s
ffmpeg -i in.mp4 -vf "tpad=start_duration=2:start_mode=clone" out.mp4
```

## Crop, rotate, overlay
```bash
ffmpeg -i in.mp4 -vf "crop=1080:1080" square.mp4                # center crop
ffmpeg -i in.mp4 -vf "transpose=1" rotated.mp4                  # 90 deg clockwise
ffmpeg -i in.mp4 -i logo.png -filter_complex "overlay=W-w-40:40" watermarked.mp4
ffmpeg -i in.mp4 -vf "drawtext=text='Hello':fontsize=64:fontcolor=white:x=(w-tw)/2:y=h-160:box=1:boxcolor=black@0.5" out.mp4
# Picture-in-picture
ffmpeg -i main.mp4 -i cam.mp4 -filter_complex "[1]scale=360:-2[p];[0][p]overlay=W-w-30:H-h-30" pip.mp4
```

## Audio
```bash
ffmpeg -i in.mp4 -af "volume=1.5" louder.mp4
ffmpeg -i in.mp4 -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5" -c:v copy clean.mp4   # denoise + normalize
ffmpeg -i music.mp3 -af "afade=t=in:d=2,afade=t=out:st=28:d=2" faded.mp3
# Mix music under voice (voice.wav, music.mp3 at 20%)
ffmpeg -i voice.wav -i music.mp3 -filter_complex "[1:a]volume=0.2[m];[0:a][m]amix=inputs=2:duration=first" mix.m4a
```

## Screen recordings
```bash
# Make a screen recording small and smooth for sharing
ffmpeg -i screen.mov -vf "fps=30,scale=1280:-2" -c:v libx264 -crf 24 -preset slow -an demo.mp4
# Speed up idle parts: cut segments then setpts, or use a dedicated editor for cursor zoom
# Frame sequence to video
ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4
# Video to frame sequence
ffmpeg -i in.mp4 -vf fps=5 frames/f_%04d.png
```

## Batch and automation
```bash
mkdir -p out
for f in *.mov; do ffmpeg -hide_banner -loglevel error -i "$f" -c:v libx264 -crf 23 -c:a aac "out/${f%.*}.mp4"; done
# Parallel with xargs
ls *.mov | xargs -P 4 -I{} ffmpeg -hide_banner -loglevel error -i {} -crf 23 out/{}.mp4
```

## Diagnostics
```bash
ffprobe -v error -show_format -show_streams in.mp4        # everything
ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate,avg_frame_rate,nb_frames -of default=nw=1 in.mp4
ffmpeg -i in.mp4 -af volumedetect -vn -f null -            # peak and mean volume
ffmpeg -encoders | grep 264                                 # available H.264 encoders
```
Variable frame rate phone footage causes sync drift: add `-vsync cfr -r 30` (or `-fps_mode cfr`) when joining or syncing audio.
