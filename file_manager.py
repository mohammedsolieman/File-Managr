import os
import shutil

# LIST FILES
def list_files(path):
    while True:
        print("\nCurrent path:", path)
        print("-" * 40)
        
        try:
            files = os.listdir(path)
        except:
            print("you are already in the main path")
            path = "/storage/emulated/0"
            continue

        for file in files:
            file_path = os.path.join(path, file)

            if os.path.isfile(file_path):
                print(file, "[FILE]")

            elif os.path.isdir(file_path):
                print(file, "[FOLDER]")

        print("-" * 40)

        folder_name = input(
            "Enter folder name, '..' to go back, "
            "or press Enter to return: "
        )

        # Press Enter
        if folder_name == "":
            return path

        # Go back
        elif folder_name == "..":
            parent_path = os.path.dirname(path)

            # If we are already at the main storage
            if parent_path == path:
                print("You are already at the main storage.")
            else:
                path = parent_path

        # Enter folder
        else:
            new_path = os.path.join(path, folder_name)

            if os.path.isdir(new_path):
                path = new_path
            else:
                print("FOLDER NOT FOUND!")


# CREATE FOLDER
def create(path):
    while True:
        try:
            folder_name = input("Enter folder name: ")
            new_path = os.path.join(path, folder_name)
            os.mkdir(new_path)
            print("Folder created successfully.")
            break
        except FileExistsError:
            print("There is a folder with this name. Please change the name.")
            

# DELETE
def delete(path):
    name = input("Enter folder name or file name: ")
    delet_path = os.path.join(path, name)
    
    if not os.path.exists(delet_path):
        print("File or folder not found.")
        return
        
    while True:
        statement = input("Are you sure you want to delete this? (y/n): ").lower()
        if statement in ["y", "n"]:
            break
        else:
            print("please enter y or n ")
            
    if statement != "y":
        print("Deletion cancelled.")
        return
    elif statement == "y":
        try:
            if os.path.isfile(delet_path):
                os.remove(delet_path)
            elif os.path.isdir(delet_path):
                os.rmdir(delet_path) 
            print("Deleted successfully.")
        except OSError:
            while True:
                answer = input("This folder has files, Are you sure to delete it? y / n: ").lower()
                if answer == "y":
                    shutil.rmtree(delet_path)
                    print("Deleted successfully")
                    break
                elif answer == "n":
                    print("Deletion cancelled")
                    break
                else:
                    print("please enter y or n")


# RENAME
def rename(path):
    current_name = input("Enter the name of the current file or folder: ")
    current_path = os.path.join(path, current_name)
    
    if not os.path.exists(current_path):
        print("The original file/folder is not found.")
        return

    new_name = input("Enter the new name for the file or folder: ")
    new_path = os.path.join(path, new_name)
    
    if os.path.exists(new_path):
        print("There is a folder/file with this name already.")
        return
        
    try:
        os.rename(current_path, new_path)
        print("Renamed successfully.")
    except:
        print("The folder/file is not found.")


# COPY
def copy(path):
    main_name = input("Enter the name of file you want to copy: ")
    main_path = os.path.join(path, main_name)

    if os.path.isfile(main_path):
        name, extension = os.path.splitext(main_name)
        count = 1

        while True:
            copy_name = name + str(count) + extension
            copy_path = os.path.join(path, copy_name)

            if not os.path.exists(copy_path):
                break
            count += 1

        shutil.copy2(main_path, copy_path)
        print("Copied successfully:", copy_name)
        
    elif os.path.isdir(main_path):
        print("You can only copy files.")
        
    else:
        print("File is not found.")


# MOVE
def move(path):
    file = input("Enter file name: ")
    source = os.path.join(path, file)

    if not os.path.isfile(source):
        print("File is not found.")
        return 

    folder = input("The name of the folder that you want to move to: ")
    destination = os.path.join(path, folder)

    if not os.path.isdir(destination):
        print("Folder is not found.")
        return 
    else:
        shutil.move(source, destination)
        print("Moved successfully.")


# SEARCH
def search(path):
    name = input("Enter the name: ")
    found = False

    for root, dirs, files in os.walk(path):
        if name in files:
            file_path = os.path.join(root, name)
            print("File found!")
            print(file_path)
            found = True

    if found == False:
        print("File not found.")


# ORGANIZE FILES
def organize(path):
    folders = {
        ".mp4": "Videos",
        ".mp3": "Music",
        ".py": "Python",
        ".jpg": "Photos",
        ".jpeg": "Photos",
        ".png": "Photos",
        ".pdf": "PDF"
    }

    files = os.listdir(path)

    for file in files:
        source = os.path.join(path, file)

        if not os.path.isfile(source):
            continue

        name, extension = os.path.splitext(file)
        extension = extension.lower()

        if extension in folders:
            folder_name = folders[extension]
            folder_path = os.path.join(path, folder_name)

            if not os.path.exists(folder_path):
                os.mkdir(folder_path)

            destination = os.path.join(folder_path, file)

            if os.path.exists(destination):
                print(file, "already exists. Skipped.")
                continue

            shutil.move(source, destination)
            print(file, "moved successfully")

    print("Organization completed!")

# ==============================
# MAIN PROGRAM
# ==============================

path = "/storage/emulated/0"
print("========== FILE MANAGER ==========")

while True:
    menu = """1. List files
2. Create folder
3. Delete
4. Rename
5. Copy
6. Move
7. Search
8. Organize files
9. Exit"""

    print("\n" + menu)
    choice = input("Enter a number: ")

    if choice == "1":
        path = list_files(path)
    elif choice == "2":
        create(path)
    elif choice == "3":
        delete(path)
    elif choice == "4":
        rename(path)
    elif choice == "5":
        copy(path)
    elif choice == "6":
        move(path)
    elif choice == "7":
        search(path)
    elif choice == "8":
        organize(path)
    elif choice == "9":
        break
    else:
        print("Please enter a number between 1 and 9")