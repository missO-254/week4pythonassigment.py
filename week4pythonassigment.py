def process_file():
    # Ask the user for a filename
    filename = input("📂 Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open("modified_output.txt", "w") as new_file:
            new_file.write(modified_content)

        print("✅ Success! 'modified_output.txt' has been created with the modified content.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except IOError:
        print(f"⚠️ Error: The file '{filename}' could not be read or written.")

# Run the function
process_file()
