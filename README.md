# MP4 Video Splitter

A Python script that splits MP4 video files into equal-length parts.

## Features

- Split any MP4 file into n equal parts
- Automatically generates output filenames
- Saves output files in the same directory as the input file
- Simple configuration via `NUM_SPLITS` variable

## Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. Install the required moviepy package:

```bash
python -m pip install moviepy==1.0.3
```

**Note:** Version 1.0.3 is recommended. Newer versions (2.x) may have compatibility issues.

2. Verify the installation:

```bash
python -c "from moviepy.editor import VideoFileClip; print('moviepy installed successfully')"
```

## Usage

### Basic Usage

1. Open `split-mp4.py` and set the `NUM_SPLITS` variable to your desired number of parts:

```python
NUM_SPLITS = 3  # Split into 3 equal parts
```

2. Run the script with your video file:

```bash
python split-mp4.py "path/to/your/video.mp4"
```

### Example

To split a video into 3 equal parts:

```bash
python split-mp4.py "C:\Videos\video.mp4"
```

This will create:
- `video_part_1.mp4`
- `video_part_2.mp4`
- `video_part_3.mp4`

All output files will be saved in the same directory as the input file.

## Configuration

Edit the `NUM_SPLITS` variable at the top of `split-mp4.py`:

```python
# ============================================================================
# CONFIGURATION: Set the number of parts to split the video into
# Change this value to split into a different number of parts (e.g., 2, 3, 4)
# ============================================================================
NUM_SPLITS = 3
```

## Special Considerations

### Processing Time

- Video splitting is CPU-intensive and can take a significant amount of time depending on:
  - Video file size
  - Video resolution and bitrate
  - Your computer's processing power
  - Number of parts being created

- For large files (1GB+), expect processing times of several minutes to hours.

### Codec

- Output files are encoded using libx264 (H.264 video codec)
- This ensures compatibility with most video players and devices
- The encoding process is what makes the operation time-consuming

### File Paths

- Use absolute paths or relative paths from the directory where you run the script
- Paths with spaces are supported (use quotes around the path)
- The script will create output files in the same directory as the input file

### Disk Space

- Ensure you have enough free disk space for the output files
- Total disk space needed ≈ (input file size) × (NUM_SPLITS)
- For example, a 1GB file split into 3 parts will require ~3GB total disk space

### Video Compatibility

- The script works with MP4 files that use standard codecs
- Some MP4 files with unusual codecs or containers may not work
- If you encounter errors, try converting your video to a standard MP4 format first

## Troubleshooting

### ModuleNotFoundError: No module named 'moviepy'

Make sure moviepy is installed:
```bash
python -m pip install moviepy==1.0.3
```

### Video Processing Errors

- Ensure the input file path is correct and the file exists
- Try with a smaller test video first
- Check that the video file is not corrupted

### Output Files Not Created

- Check that you have write permissions in the output directory
- Ensure there is enough free disk space
- Check the console output for error messages

## License

This script uses MoviePy, which is licensed under the MIT License.