import language_tool_python

# Initialize the LanguageTool for English (US)
tool = language_tool_python.LanguageTool('en-US')

# Function to detect and correct all errors
def correct_text(input_text):
    # Check for errors using LanguageTool
    matches = tool.check(input_text)

    # If no errors are found, return the original sentence
    if len(matches) == 0:
        return input_text, "No errors found."

    # Otherwise, return the corrected sentence
    corrected_text = tool.correct(input_text)
    
    return corrected_text, f"Number of issues corrected: {len(matches)}"

# Main function to take input from the user
def main():
    # Get input from the user
    user_input = input("Enter a sentence or text to check for errors: ")

    # Get corrected text and message about the errors
    corrected_text, message = correct_text(user_input)

    # Output the message and the corrected text
    print(f"\n{message}")
    print(f"Corrected sentence: {corrected_text}")

# Run the main function
if __name__ == "__main__":
    main()