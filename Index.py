def read_and_modify_file():
    # Step 1: Ask the user for the filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Step 2: Try opening and reading the file
        with open(filename, 'r') as file:
            content = file.read()
            print("\nOriginal file content:\n")
            print(content)

        # Step 3: Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Step 4: Write the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"\nModified content written to '{new_filename}'")

    except FileNotFoundError:
        print(f"\n❌ Error: The file '{filename}' was not found.")
    except IOError:
        print(f"\n❌ Error: There was a problem reading the file '{filename}'.")

# Run the program
read_and_modify_file()
