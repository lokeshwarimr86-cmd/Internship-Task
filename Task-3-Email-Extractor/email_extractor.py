import re

with open("Task-3-Email-Extractor/input.txt", "r") as file:
    text = file.read()

emails = re.findall(r'[\w.-]+@[\w.-]+\.\w+', text)

with open("Task-3-Email-Extractor/emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Email addresses extracted successfully!")
print(emails)
