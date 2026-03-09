from moviepy.editor import VideoFileClip
import os
import sys

# ============================================================================
# CONFIGURATION: Set the number of parts to split the video into
# Change this value to split into a different number of parts (e.g., 2, 3, 4)
# ============================================================================
NUM_SPLITS = 3

def split_video(input_path, num_splits):
    """
    Split an MP4 file into equal parts.
    
    Args:
        input_path: Path to the original video
        num_splits: Number of equal parts to split the video into
    """
    video = VideoFileClip(input_path)
    total_duration = video.duration
    segment_duration = total_duration / num_splits
    
    # Get the directory and filename from input_path
    input_dir = os.path.dirname(input_path)
    input_filename = os.path.basename(input_path)
    filename_without_ext = os.path.splitext(input_filename)[0]
    
    # Create each segment
    for i in range(num_splits):
        start_time = i * segment_duration
        end_time = (i + 1) * segment_duration
        
        # For the last segment, use the full duration to avoid rounding issues
        if i == num_splits - 1:
            end_time = total_duration
        
        # Generate output filename
        output_filename = f"{filename_without_ext}_part_{i + 1}.mp4"
        output_path = os.path.join(input_dir, output_filename)
        
        # Extract and save segment
        segment = video.subclip(start_time, end_time)
        segment.write_videofile(output_path, codec="libx264")
    
    video.close()

# Main execution
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python split-mp4.py <input_file>")
        print(f"The video will be split into {NUM_SPLITS} equal parts.")
        sys.exit(1)
    
    input_file = sys.argv[1]
    split_video(input_path=input_file, num_splits=NUM_SPLITS)
