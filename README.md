# Regex Data Extraction Assignment

This repository contains a Regex implementation to extract data received from the API and convert them into useful info for the user

## ---  Setup instruction  ---
Clone this repository into your local pc:
bash:
   git clone https://github.com/{YourUsername}/alu_regex-data-extraction-{YourUsername}.git
   cd alu_regex-data-extraction-{YourUsername}
   
## Usage
* In Linux envirnment, make sure that 'regex_extraction.py' and 'test_data.txt' are in the same directory
* In a Windows environment(VS Code, PyCharm, ...), it might check in the parent directory instead of the current one. In that case, copy and paste 'test_data.txt' in parent folder of scripts

1. Open `regex_extraction.py`.
2. Run the script using Python 3.
3. Observe that the output of extracted data in the console should be structured like this <img width="953" height="749" alt="Screenshot 2025-09-23 100027" src="https://github.com/user-attachments/assets/3222bf0c-9e4d-4935-af72-09365f5aa2a0" />

## Features

- Extracts emails, URLs, phone numbers, credit card numbers, and more using Python regex.
- Easy to test with the included sample data.
- Handles multiple input formats (e.g., phone numbers with dashes, dots, or parentheses).
- Supports both 12-hour and 24-hour time formats.
- Extracts structured data using regex patterns only.
- Output is formatted for readability.


## Author

Eric Hategekimana – ALU Student
