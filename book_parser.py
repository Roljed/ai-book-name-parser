"""
Book Parser - AI-Powered File Renaming Tool

This script uses AI (via Ollama) to intelligently parse and rename book files
in a directory. It can convert poorly formatted filenames into proper book titles
with correct spacing, capitalization, and formatting.

Features:
- Scans directories recursively for files
- Uses AI to generate proper book titles from filenames
- Supports multiple rename modes: none (preview only), bulk, and prompt
- Cross-platform filename sanitization (Windows, Linux, macOS)
- Provides detailed feedback on processing results

Requirements:
- OpenAI Python library
- Ollama running locally on port 11434
- A compatible model (e.g., llama3, mistral, gemma)

Compatibility:
- Works on Windows, Linux, and macOS
- Handles filesystem-specific filename restrictions automatically

Usage:
    python book_parser.py
"""

import re
from pathlib import Path

from openai import OpenAI

# Initialize OpenAI client to connect to local Ollama instance
client = OpenAI(
    api_key="ollama",  # Dummy API key for Ollama
    base_url="http://localhost:11434/v1",  # Local Ollama server endpoint
)


def sanitize_filename(name: str) -> str:
    """
    Remove or replace illegal characters for cross-platform filename compatibility.

    This function ensures the generated filename is valid across different operating
    systems (Windows, Linux, macOS) by removing or replacing problematic characters
    while maintaining readability. It applies the most restrictive rules to ensure
    maximum compatibility.

    Args:
        name (str): The original filename or title to sanitize

    Returns:
        str: A sanitized filename safe for use on Windows, Linux, and macOS filesystems

    Examples:
        >>> sanitize_filename("Book: A Title")
        "Book - A Title"
        >>> sanitize_filename("File<>Name")
        "FileName"
        >>> sanitize_filename("File/Path\\Name")
        "FilePathName"
    """
    # Replace colon with dash for better readability
    name = name.replace(":", " -")

    # Remove or replace illegal characters for cross-platform compatibility
    # Windows: < > : " / \ | ? *
    # Linux/macOS: / (and \0, but that's rare in filenames)
    # We use the most restrictive set for maximum compatibility
    name = re.sub(r'[<>:"/\\|?*]', "", name)

    # Remove control characters (ASCII 0-31) and DEL (127)
    name = re.sub(r"[\x00-\x1f\x7f]", "", name)

    # Collapse multiple whitespace into single spaces and trim
    name = re.sub(r"\s+", " ", name).strip()

    # Remove leading/trailing dots and spaces (problematic on Windows)
    name = name.strip(" .")

    # Ensure the name isn't empty after sanitization
    if not name:
        name = "untitled"

    # Check for reserved names on Windows (even though we want cross-platform support)
    reserved_names = {
        "CON",
        "PRN",
        "AUX",
        "NUL",
        "COM1",
        "COM2",
        "COM3",
        "COM4",
        "COM5",
        "COM6",
        "COM7",
        "COM8",
        "COM9",
        "LPT1",
        "LPT2",
        "LPT3",
        "LPT4",
        "LPT5",
        "LPT6",
        "LPT7",
        "LPT8",
        "LPT9",
    }
    if name.upper() in reserved_names:
        name = f"{name}_file"

    return name


def get_readable_title(raw_name: str) -> str:
    """
    Convert a raw filename into a properly formatted book title using AI.

    This function sends the raw filename to a local Ollama AI model to generate
    a human-readable book title with proper spacing, capitalization, and formatting.
    The AI is instructed to preserve acronyms and create natural, readable titles.

    Args:
        raw_name (str): The original filename stem (without extension) to process

    Returns:
        str: A properly formatted book title, or an error message if processing fails

    Examples:
        >>> get_readable_title("the_great_gatsby")
        "The Great Gatsby"
        >>> get_readable_title("lotr_fellowship_ring")
        "LOTR Fellowship Ring"

    Note:
        Requires Ollama to be running locally with a compatible model (e.g., llama3).
        If the AI request fails, returns an error message starting with "[Error]".
    """
    prompt = (
        f"Convert this filename into a proper book title.\n"
        f"- Use correct spacing and capitalization.\n"
        f"- Keep original acronym.\n"
        f"- Give back only the title, without any additional text.\n"
        f"- Keep it natural and readable.\n"
        f"Filename: {raw_name}"
    )
    try:
        response = client.chat.completions.create(
            model="llama3",  # or "mistral", "gemma", etc.
            messages=[{"role": "user", "content": prompt}],
        )
        content = response.choices[0].message.content
        if content is None:
            return "[Error] No content received from AI model"
        output = content.strip()
        parsed_title = output.replace('"', "").replace('"', "").strip()
        return parsed_title
    except Exception as e:
        return f"[Error] {e}"


def rename_file(original_path: Path, new_name: str):
    """
    Rename a file to use the new AI-generated title.

    This function safely renames a file by first sanitizing the new name to ensure
    it's valid across different operating systems (Windows, Linux, macOS), then
    attempting the rename operation. The file extension is preserved during the
    rename process.

    Args:
        original_path (Path): Path object representing the original file
        new_name (str): The new name for the file (will be sanitized automatically)

    Returns:
        bool: True if the rename was successful, False if it failed

    Side Effects:
        - Prints success message with new filename if rename succeeds
        - Prints error message if rename fails
        - Physically renames the file on the filesystem if successful

    Examples:
        >>> rename_file(Path("old_file.pdf"), "New Book Title")
        Renamed to: New Book Title.pdf
        True
    """
    sanitized_name = sanitize_filename(new_name)
    new_file = original_path.with_name(f"{sanitized_name}{original_path.suffix}")
    try:
        original_path.rename(new_file)
        print(f"Renamed to: {new_file.name}")
        return True
    except Exception as e:
        print(f"Rename failed: {e}")
        return False


def scan_directory(folder_path: str, rename_mode: str = "none"):
    """
    Scan a directory and process files based on the specified rename mode.

    This is the main function that orchestrates the file processing workflow.
    It recursively scans the specified directory, processes each file through
    the AI title generator, and handles renaming based on the selected mode.

    Args:
        folder_path (str): Path to the directory to scan
        rename_mode (str, optional): How to handle renaming. Options:
            - "none": Preview only, no actual renaming
            - "bulk": Automatically rename all files
            - "prompt": Ask user confirmation for each file
            Defaults to "none".

    Raises:
        ValueError: If the provided folder_path is not a valid directory

    Side Effects:
        - Prints detailed progress information
        - May rename files based on the specified mode
        - Prints summary of successful and failed operations

    Examples:
        >>> scan_directory("/path/to/books", "none")
        # Previews all potential renames without making changes

        >>> scan_directory("/path/to/books", "bulk")
        # Automatically renames all files

        >>> scan_directory("/path/to/books", "prompt")
        # Asks for confirmation before each rename
    """
    p = Path(folder_path)
    if not p.is_dir():
        raise ValueError(f"{folder_path} is not a valid directory.")

    print(f"Scanning directory: {folder_path}\n")
    files = [f for f in p.rglob("*") if f.is_file()]
    print(f"\nFound {len(files)} files. Interpreting...\n")
    failed_files = []

    for file in files:
        original_stem = file.stem
        title = get_readable_title(original_stem)

        print(f"\nOriginal: {file.name}")
        print(f"Parsed  : {title}")

        if rename_mode == "bulk":
            if not rename_file(file, title):
                failed_files.append(file)
        elif rename_mode == "prompt":
            user_input = input("Rename this file? [y/N]: ").strip().lower()
            if user_input == "y":
                if not rename_file(file, title):
                    failed_files.append(file)

    if failed_files:
        print("\nFailed to rename the following files:")
        for f in failed_files:
            print(f" - {f.name}")
    else:
        print("\nAll files processed successfully.")


if __name__ == "__main__":
    """
    Main execution block - Interactive command-line interface.

    This block runs when the script is executed directly (not imported).
    It provides an interactive interface for users to specify:
    1. The folder path to scan
    2. The rename mode (none/bulk/prompt)

    The interface is user-friendly with clear prompts and accepts
    single-letter shortcuts for rename mode selection.
    """
    # Get folder path from user
    folder = input("Enter folder path: ").strip()

    # Get rename mode preference from user
    mode_input = input("Choose rename mode - [n]one, [b]ulk, [p]rompt: ").strip().lower()
    rename_mode = "none"  # Default to safe preview mode
    if mode_input == "b":
        rename_mode = "bulk"
    elif mode_input == "p":
        rename_mode = "prompt"

    # Execute the main scanning and processing function
    scan_directory(folder, rename_mode)
