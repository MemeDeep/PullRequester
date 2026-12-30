def is_palindrome(text: str) -> bool:
  # Keep only alphanumeric characters and convert to lowercase
  cleaned = "".join(char.lower() for char in text if char.isalnum())
  return cleaned == cleaned[::-1]


# Example usage
user_input = input("Enter a word or phrase: ")
if is_palindrome(user_input):
  print("Yes, it's a palindrome.")
else:
  print("No, it's not a palindrome.")