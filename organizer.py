import os
import shutil

folder_path = r"C:\Users\abdul\OneDrive\Documents\Python Projects (AM)\New folder\Testing Files\TestingZone"

files = os.listdir(folder_path)

for file_name in files:
    
    full_file_path = os.path.join(folder_path, file_name)
    
    if os.path.isdir(full_file_path):
        continue
    if file_name.endswith(".png") or file_name.endswith(".jpg") or file_name.endswith(".jpeg"):
        target_folder = "Images"
    elif file_name.endswith(".mp3") or file_name.endswith(".aac") or file_name.endswith(".m4a"):
        target_folder = "Audios"
    elif file_name.endswith(".mp4") or file_name.endswith(".wmv") or file_name.endswith(".mkv"):
        target_folder = "Videos"
    elif file_name.endswith(".pdf") or file_name.endswith(".txt") or file_name.endswith(".docx"):
        target_folder = "Documents"
    else:
        target_folder = "Others"

    target_path = os.path.join(folder_path, target_folder)
    if not os.path.exists(target_path):
        os.makedirs(target_path)

    new_location = os.path.join(target_path, file_name)
    shutil.move(full_file_path, new_location)
    
    print(f"Moved: {file_name} -> {target_folder}")

print("Organization Complete!\nCheck Your Folder")
