import os
import shutil

def move_jpg_files(source_dir, dest_dir):
    # Create the destination directory if it doesn't exist
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        print(f"Created directory: {dest_dir}")

    # Count moved files
    moved_count = 0

    # Iterate through all files in the source directory
    for filename in os.listdir(source_dir):
        # Check if the file ends with .jpg (case-insensitive)
        if filename.lower().endswith('.jpg'):
            source_path = os.path.join(source_dir, filename)
            dest_path = os.path.join(dest_dir, filename)
            
            # Move the file
            shutil.move(source_path, dest_path)
            print(f"Moved: {filename}")
            moved_count += 1

    print(f"Task complete. Total files moved: {moved_count}")
