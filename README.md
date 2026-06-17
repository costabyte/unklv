# unklv

Recover video from firewire DV recorders such as the HVR-DR60 and DSR-DU1 that write DV essence inside a non-standard MXF wrapper players cannot read.

## The problem

These units record to `.dvd` files. The DV video and audio inside is fine, but it is wrapped in an MXF style KLV container with no MXF header partition, so:

- FFmpeg's `mxf` demuxer ignores it, as there is no partition pack to map tracks from.
- FFmpeg's `dv` demuxer picks it up by content sniffing, then misaligns by the 20-byte packet header on every frame.

Fix is to strip the KLV wrapper and write raw DV.

## Usage

```sh
py unklv.py input.dvd output.dv
```
