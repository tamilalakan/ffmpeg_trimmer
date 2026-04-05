import os
import ffmpeg
import time




def get_input():

    movie_name = input("Enter the Movie Name or Path (Add Video Format also)- ")
    time.sleep(1)
    print("\n")

    output_file_name = input("Enter the Output File Name (Add Video Format also)- ")
    time.sleep(1)
    print("\n")

    start_time = input("Enter the Start Time (Format: 00:00:00)- ")
    time.sleep(1)
    print("\n")

    end_time = input("Enter the End Time (Format: 00:00:00)- ")
    time.sleep(1)
    print("\n")

    return movie_name, output_file_name, start_time, end_time

def ffmpeg_(input_path, output_path, start_time, end_time):

    input_dir = os.path.dirname(os.path.abspath(input_path))
    
   
    output_path = os.path.join(input_dir, output_path)
    
    print(f"✂️  Trimming: {input_path}")
    print(f"📁 Saving to: {output_path}")
    print(f"⏱️  Duration: From {start_time}s to {end_time}s...","\n")
    

    try:
        (
            ffmpeg
            .input(input_path, ss=start_time, to=end_time)            
            .output(output_path, map='0', c='copy')
            .run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
        )
        print(f"✅ Success! {output_path} contains all original streams.")
        return "S"
        
    except ffmpeg.Error as e:
        
        print("❌ An error occurred:")
        print(e.stderr.decode('utf8'))

        return "F"

movie_name, output_file, start_time, end_time = get_input()

result = ffmpeg_(movie_name, output_file ,start_time, end_time)

input_dir = os.path.dirname(os.path.abspath(movie_name))
output_path = os.path.join(input_dir, output_file)

if result == "S":
    print(f"🎉 Video trimmed successfully! Output saved at: {output_path}")