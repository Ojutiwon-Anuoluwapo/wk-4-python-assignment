def read_and_modify_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except IOError:
        print(f"Error: The file '{filename}' cannot be read.")
        return

    # Example modification: convert all text to uppercase
    modified_content = content.upper()

    # Create new filename by adding '_modified' before extension
    if '.' in filename:
        name_parts = filename.rsplit('.', 1)
        new_filename = f"{name_parts[0]}_modified.{name_parts[1]}"
    else:
        new_filename = f"{filename}_modified"

    try:
        with open(new_filename, 'w', encoding='utf-8') as new_file:
            new_file.write(modified_content)
    except IOError:
        print(f"Error: Writing to file '{new_filename}' failed.")
        return

    print(f"Modified content has been written to '{new_filename}' successfully.")

if __name__ == "__main__":
    read_and_modify_file()
