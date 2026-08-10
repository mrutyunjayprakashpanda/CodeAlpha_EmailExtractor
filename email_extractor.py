import re

# Input and output file names
input_file = "input.txt"
output_file = "output.txt"

# Read the input file
with open(input_file, "r", encoding="utf-8") as file:
	text = file.read()

# Regular expression for finding email addresses
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Find all email addresses
emails = re.findall(email_pattern, text)

# Remove duplicate email addresses while preserving order
emails = list(dict.fromkeys(emails))

# Save extracted emails to output file
with open(output_file, "w", encoding="utf-8") as file:
	for email in emails:
		file.write(email + "\n")

# Display results
print("=" * 45)
print("       CODEALPHA EMAIL EXTRACTOR")
print("=" * 45)

print("\nEmails found:")
if emails:
	for email in emails:
		print(email)
	print("\nTotal email addresses found:", len(emails))
	print("Emails saved to:", output_file)
else:
	print("No email addresses were found.")

print("\nProgram completed successfully.")
