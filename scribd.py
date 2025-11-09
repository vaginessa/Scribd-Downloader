#!/usr/bin/env python3

from bs4 import BeautifulSoup
import requests
import sys
import shutil
import os

# Change to the script's directory
os.chdir(sys.path[0])

# --- Argument Parsing and Usage ---
if len(sys.argv) == 1:
    print('Usage: python3 scribd.py <scribd_document_url>')
    print()
    print('For selectable text PDFs (outputs a .txt file):')
    print('- example: python3 scribd.py https://www.scribd.com/document/55949937/33-Strategies-of-War')
    print()
    print('For image-based PDFs (outputs a folder of images); use the -p option:')
    print('- example: python3 scribd.py http://scribd.com/doc/17142797/Case-in-Point -p')
    exit()

# --- Initial Web Request and Parsing ---
try:
    print(f"Fetching document from: {sys.argv[1]}")
    response = requests.get(sys.argv[1])
    response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
except requests.exceptions.RequestException as e:
    print(f"Error fetching URL: {e}")
    exit()

soup = BeautifulSoup(response.text, 'html.parser')
extracted_text = ''
page_number = 1

# --- Title Extraction and File/Directory Setup ---
title_tag = soup.find('title')
if title_tag:
    document_title = title_tag.get_text().replace(' ', '_')
    print(f"Document Title: {title_tag.get_text()}")
else:
    print("Could not find the document title. Using a default name.")
    document_title = "scribd_document"

# Check if we are in text mode or image mode
is_image_mode = len(sys.argv) > 2 and sys.argv[2] == '-p'

# Prepare output file or directory
if not is_image_mode:
    output_filename = f"{document_title}.txt"
    if os.path.exists(output_filename):
        os.remove(output_filename)
else:
    output_directory = document_title
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)
print()

# --- Content Extraction Logic ---
print("---")
print("WARNING: The content extraction logic of this script is outdated.")
print("Scribd.com has changed its website structure, and this script can no longer automatically download document content.")
print("The original method of finding '.jsonp' files no longer works.")
print("This script would need a complete rewrite of its scraping logic to function again, which is a complex task.")
print("---")


# --- Final Output ---
# Since the extraction logic is non-functional, we will not write any file.
if not is_image_mode:
    # We could write an empty file, but it's better to do nothing.
    pass
    # print(f"\nWriting extracted text to {output_filename}...")
    # with open(output_filename, 'w', encoding='utf-8') as feed:
    #     feed.write(extracted_text)
    # print("Done.")
