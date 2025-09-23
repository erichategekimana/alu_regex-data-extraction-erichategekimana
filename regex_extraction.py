import re

# Create variables of regex patterns for all 8 types of data
email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
url_pattern = r'https?:\/\/(?:www\.)?[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?:/[A-Za-z0-9._~:/?#@!$&\'()*+,;=-]*)?'
phone_pattern = r'(?:\(\d{3}\)\s?|\d{3}[-.])\d{3}[-.]\d{4}'
credit_pattern = r'(?:\d{4}[- ]?){3}\d{4}'
time_pattern = r'(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?(?:AM|PM|am|pm))?'
html_pattern = r'<[^>]+>'
hashtag_pattern = r'#\w+'
currency_pattern = r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'


# Import and read the file where data is contained

try:
    with open('test_data.txt', 'r') as file:
        text = file.read()
except FileNotFoundError:
    print("Error: test_data.txt not found in the same folder as this script.")
    print()
    exit()

# Extract information from the file(text)
# Here, we used a dictionary for better control of the results
data = {
    "Emails": re.findall(email_pattern, text),
    "URLs": re.findall(url_pattern, text),
    "Phones": re.findall(phone_pattern, text),
    "Credit Cards": re.findall(credit_pattern, text),
    "Times": re.findall(time_pattern, text),
    "HTML Tags": re.findall(html_pattern, text),
    "Hashtags": re.findall(hashtag_pattern, text),
    "Currency Amounts": re.findall(currency_pattern, text),
}


# print result for user
# for better and cleaner results, we're using a loop to go through each item one by one

print()
print()
for key, value in data.items():
    if value:   # it will print only if matches exist
        print(f"{key}:")
        for item in value:
            print(f"  - {item}")
    else:
        print(f"{key}: No matches found")
print()
print()
