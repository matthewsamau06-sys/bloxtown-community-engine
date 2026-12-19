# BloxTown Community Engine
An independent starter toolkit for creating block-character animated stories in Blender. Not affiliated with Roblox. Early prototype, not a complete story generator.

## Quick start
Install Blender 4.2 or newer on a desktop. From this directory run:

```sh
blender -b -t 4 --python demo.py -- output
```
Open `output/community_demo.blend` and press Space to preview the five-second walking scene. To render PNG frames, append `--render` to the command. With FFmpeg installed, assemble them:

```sh
ffmpeg -framerate 24 -i output/frame_%04d.png -c:v libx264 -pix_fmt yuv420p demo.mp4
```

The scene includes original procedural geometry, a generic character, simple limb animation, a camera and daylight. No paid API is required. The optional sample narration is generated with a generic eSpeak voice; it is not synchronized to the demo. Replace it with your own licensed narration.

## Status
Python syntax checked; Blender runtime and rendering have not yet been tested. Walking is a simple procedural gait, not foot-contact solved. Contributions and reproducible bug reports are welcome. Do not commit credentials or private assets.
