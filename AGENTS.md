# Repository Guide

This project creates transcript files, especially `.srt`, for YouTube and Bilibili videos.

## Workflow

- Use `uv` for Python setup, commands, scripts, and tests.
- Keep generated downloads, audio extracts, and transcript outputs out of Git unless the user explicitly asks to track a fixture.
- If video download is required, use the sibling downloader at `../vdnld`.
- Pass `--quality lowest` to `../vdnld` when downloading media, because this project optimizes for fast transcript creation rather than video quality.
- Prefer platform captions/subtitles when available before downloading full media.

## Commands

```bash
uv sync
uv run vtran --help
```

If using the downloader:

```bash
cd ../vdnld
uv run vdnld "<video-url>" --quality lowest -o ../vtran/downloads/video.mp4
```
