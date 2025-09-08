import re

text = "My email is test@example.com and my phone is +1-800-555-1234"

# Match an email
email = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
print(email.group())

# Match a phone number
phone = re.search(r"\+?\d{1,3}-\d{3}-\d{3}-\d{4}", text)
print(phone.group())

# Find all words
words = re.findall(r"\b\w+\b", text)
print(words)

# Find all digits
digits = re.findall(r"\d+", text)
print(digits)

# Replace all digits with *
masked = re.sub(r"\d", "*", text)
print(masked)

# Match a string that starts with 'My'
start = re.match(r"My", text)
print(start.group() if start else "No match")

# Match words ending with 'ing'
ing_words = re.findall(r"\b\w+ing\b", "I am running and swimming.")
print(ing_words)

# Check if string is a valid identifier
identifier = re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_]*", "my_var123")
print(identifier is not None)

# Split text by non-word characters
split_text = re.split(r"\W+", text)
print(split_text)

# Match capitalized words
capitalized = re.findall(r"\b[A-Z][a-z]*\b", "Hello World from OpenAI")
print(capitalized)
