# FFmpeg Trimmer

A simple Python tool for trimming video files using `ffmpeg` and `ffmpeg-python`.

## Features

- Prompts for an input video file path and an output filename
- Accepts start and end times in `HH:MM:SS` format
- Uses stream copy to preserve original audio and video quality

## Requirements

- Python 3.x
- `ffmpeg` installed and available on your system `PATH`
- Python packages listed in `requirements.txt`

## Installation

1. Install `ffmpeg` for your platform:
   - Windows: download from https://ffmpeg.org/download.html and add to `PATH`
   - macOS: `brew install ffmpeg`
   - Linux: use your package manager, e.g. `sudo apt install ffmpeg`

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script and follow the prompts:

```bash
python video_trimmer.py
```

When prompted:

- Enter the input video file name or full path (including extension)
- Enter the output file name (including extension)
- Enter the start time as `00:00:00`
- Enter the end time as `00:00:00`

Example:

- Input: `sample.mp4`
- Output: `trimmed_sample.mp4`
- Start time: `00:01:00`
- End time: `00:02:30`

## Notes

- The output file is saved in the same directory as the input file.
- The script uses `ffmpeg` with `c='copy'` to avoid re-encoding.
- If an error occurs, the script prints the `ffmpeg` error message.
