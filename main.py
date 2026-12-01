import base64
import hashlib


first_input = input("Enter the user name: ")
second_input = input("Enter the password: ")
third_input = input("Enter the website: ")

# Join the values with a separator so their boundaries are preserved.
combined_input = "fire".join((first_input, second_input, third_input))
sha3_digest = hashlib.sha3_256(combined_input.encode("utf-8")).digest()
encoded_result = base64.b64encode(sha3_digest).decode("ascii")

print(encoded_result)