import os
import shutil

# 1. Define the directory you want to clean up
# Replace this with your actual path (e.g., "C:/Users/YourName/Downloads")
TARGET_DIR = "./TestFolder" 

# 2. Define your file type mappings
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Executables": [".exe", ".msi", ".dmg"]
}

def sort_files(directory):
    # Ensure the target directory exists
    if not os.path.exists(directory):
        print(f"Error: The directory '{directory}' does not exist.")
        return

    print(f"Scanning directory: {directory}...\n")
    
    # Loop through all items in the target directory
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        
        # Skip folders; we only want to sort files
        if os.path.isdir(item_path):
            continue
            
        # Get the file extension (lowercase to keep it consistent)
        _, extension = os.path.splitext(item)
        extension = extension.lower()
        
        # Find the correct folder category for the extension
        moved = False
        for folder_name, extensions in FILE_TYPES.items():
            if extension in extensions:
                # Create the category folder if it doesn't exist yet
                destination_folder = os.path.join(directory, folder_name)
                os.makedirs(destination_folder, exist_ok=True)
                
                # Move the file
                destination_path = os.path.join(destination_folder, item)
                shutil.move(item_path, destination_path)
                print(f"Moved: {item} ➔ {folder_name}/")
                moved = True
                break
        
        # Optional: Move unknown files to an "Others" folder
        if not moved and extension:  # ignores files with no extension
            others_folder = os.path.join(directory, "Others")
            os.makedirs(others_folder, exist_ok=True)
            shutil.move(item_path, os.path.join(others_folder, item))
            print(f"Moved: {item} ➔ Others/")

    print("\nSorting complete!")

if __name__ == "__main__":
    sort_files(TARGET_DIR)