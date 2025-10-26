import os

backup_from = [
  r"C:\Users\antho\Desktop\Pretend Drive"
]

backup_to = "C:/Users/antho/Desktop/Pretend Drive 2"

for backup_dir in backup_from:

  print(os.path.isdir(backup_dir))
  
  if not os.path.isdir(backup_dir):
    print(f"Skipping '{backup_dir}' as it not a directory.")
    continue

  for root, dirs, files in os.walk(backup_dir):
    print("Current directory:", root)
    print("Subdirectories:", dirs)
    print("Files:", files)

  
