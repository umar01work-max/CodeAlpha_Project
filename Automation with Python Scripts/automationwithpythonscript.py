""""
Automation with Python Scripts
This script supports three small task automation utilities:
1. Move all .jpg/.jpeg files from one folder to another.
2. Extract all email addresses from a .txt file and save them to another file.
3. Scrape the title from a webpage and save it to a file.
Key concepts used: os, shutil, re, requests, file handling.
"""

import os
import re
import shutil

try:
    import requests
except ImportError:
    requests = None


def move_jpg_files(source_folder, destination_folder):
    """Move all JPG/JPEG files from source to destination."""
    if not os.path.isdir(source_folder):
        raise FileNotFoundError(f"Source folder not found: {source_folder}")

    os.makedirs(destination_folder, exist_ok=True)
    moved_files = []

    for filename in os.listdir(source_folder):
        if filename.lower().endswith(('.jpg', '.jpeg')):
            src_path = os.path.join(source_folder, filename)
            dest_path = os.path.join(destination_folder, filename)
            shutil.move(src_path, dest_path)
            moved_files.append(filename)

    return moved_files


def extract_emails_from_file(input_file_path, output_file_path):
    """Extract email addresses from text file and save unique values."""
    if not os.path.isfile(input_file_path):
        raise FileNotFoundError(f"Input file not found: {input_file_path}")

    with open(input_file_path, 'r', encoding='utf-8', errors='ignore') as input_file:
        content = input_file.read()

    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    emails = sorted(set(re.findall(email_pattern, content)))

    with open(output_file_path, 'w', encoding='utf-8') as output_file:
        for email in emails:
            output_file.write(email + '\n')

    return emails


def scrape_webpage_title(url, output_file_path):
    """Scrape the title tag from a webpage and save it to a file."""
    if requests is None:
        raise RuntimeError('The requests library is required for webpage scraping.')

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    title_match = re.search(r'<title>(.*?)</title>', response.text, re.IGNORECASE | re.DOTALL)
    title = title_match.group(1).strip() if title_match else 'Title not found'

    with open(output_file_path, 'w', encoding='utf-8') as output_file:
        output_file.write(title + '\n')

    return title


def print_menu():
    print('\n=== Task Automation Menu ===')
    print('1. Move all .jpg/.jpeg files from one folder to another')
    print('2. Extract email addresses from a .txt file and save them')
    print('3. Scrape webpage title and save it to a file')
    print('4. Exit')


def main():
    print('Automation with Python Scripts')
    print('Choose one of the available automation tasks.')

    while True:
        print_menu()
        choice = input('Enter your choice (1-4): ').strip()

        if choice == '1':
            source = input('Enter the source folder path: ').strip()
            destination = input('Enter the destination folder path: ').strip()
            try:
                moved_files = move_jpg_files(source, destination)
                print(f'Moved {len(moved_files)} file(s):')
                for file_name in moved_files:
                    print(f' - {file_name}')
            except Exception as error:
                print(f'Error: {error}')

        elif choice == '2':
            input_file = input('Enter the path of the .txt file to read: ').strip()
            output_file = input('Enter the path for the output email file: ').strip()
            try:
                emails = extract_emails_from_file(input_file, output_file)
                print(f'Found {len(emails)} unique email(s). Saved to {output_file}.')
            except Exception as error:
                print(f'Error: {error}')

        elif choice == '3':
            if requests is None:
                print('Error: requests library is not installed. Install it using pip to use this feature.')
                continue
            url = input('Enter the webpage URL: ').strip()
            output_file = input('Enter the path for the title output file: ').strip()
            try:
                title = scrape_webpage_title(url, output_file)
                print(f'Webpage title saved: {title}')
            except Exception as error:
                print(f'Error: {error}')

        elif choice == '4':
            print('Exiting. Goodbye!')
            break

        else:
            print('Invalid choice. Please enter 1, 2, 3, or 4.')


if __name__ == '__main__':
    main()
