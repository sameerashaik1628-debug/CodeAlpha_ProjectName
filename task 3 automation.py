TASK 3: Task Automation with Python Scripts
Goal: Automate a small, real-life repetitive task.

 Email Extractor Pro

CodeAlpha Python Programming Internship - Task 3

Project Overview

Email Extractor Pro is a Python automation script that automatically extracts all email addresses from a text file and stores them in a separate report file.

This project demonstrates how repetitive tasks can be automated using Python, reducing manual effort and improving efficiency.


---

Features

Extracts email addresses from text files

Removes duplicate email addresses

Sorts emails alphabetically

Creates output folder automatically

Generates a professional extraction report

Displays total number of emails found

Includes error handling for missing files


---

Technologies Used

Python 3

Regular Expressions (re)

OS Module (os)

Date and Time Module (datetime)

File Handling


---

Project Structure

Email-Extractor-Pro/
│
├── email_extractor.py
├── input.txt
├── output/
│   └── extracted_emails.txt
└── README.md


---

Source Code

import re
import os
from datetime import datetime

INPUT_FILE = "input.txt"
OUTPUT_FOLDER = "output"
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, "extracted_emails.txt")

Create output directory

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

try:

Check if input file exists

if not os.path.exists(INPUT_FILE):
raise FileNotFoundError(f"'{INPUT_FILE}' not found.")

Read file content

with open(INPUT_FILE, "r", encoding="utf-8") as file:
content = file.read()

Extract email addresses

email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+.[a-zA-Z]{2,}"
emails = re.findall(email_pattern, content)

Remove duplicates and sort

unique_emails = sorted(set(emails))

Save extracted emails

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
file.write("EMAIL EXTRACTION REPORT\n")
file.write("=" * 30 + "\n")
file.write(f"Generated On: {datetime.now()}\n")
file.write(f"Total Emails Found: {len(unique_emails)}\n\n")

for email in unique_emails:    
    file.write(email + "\n")

print("\nEmail Extraction Completed Successfully!")
print(f"Total Emails Found: {len(unique_emails)}")
print(f"Output Saved To: {OUTPUT_FILE}")

except FileNotFoundError as e:
print("Error:", e)

except Exception as e:
print("Unexpected Error:", e)


---

How It Works

1. Reads data from the input text file.


2. Searches for email addresses using Regular Expressions.


3. Removes duplicate email addresses.


4. Sorts the extracted emails.


5. Generates a report file.


6. Displays extraction statistics on the console.




---

How to Run

Step 1

Install Python 3.

Step 2

Create an "input.txt" file and add text containing email addresses.

Step 3

Run the script:

python email_extractor.py


---

Sample Console Output

Email Extraction Completed Successfully!
Total Emails Found: 3
Output Saved To: output/extracted_emails.txt


---

Concepts Demonstrated

Task Automation

File Handling

Regular Expressions

Error Handling

Directory Management


---

Future Enhancements

Extract phone numbers

Extract URLs

Export results to CSV

Build a graphical user interface (GUI)


---

Learning Outcome

Through this project, learners understand how Python can automate real-world repetitive tasks using file handling, regular expressions, and structured programming techniques.


---

Author

Shaik Sameera Nighar

CodeAlpha Python Programming Internship

Add th simple source code instead of length