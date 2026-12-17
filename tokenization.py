import urllib.request

file_path = "the-verdict.txt"

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

print("Total number of characters in the text:", len(raw_text))
print(raw_text[:99])  # Print the first 1000 characters of the text

print("\nThe goal is the train a small model to predict the next word in a sequence of words.\n" + 
            "accuracy and perplexity will be used for the eval of the model.")




import re
text = "hello world! this is a test!"
result = re.split(r'(\s)', text)
print(result)

# splitting (tokenizing) the text on white space


''' problem: white spaces are being treated as tokens.
    problem: puncuation are being treated as part of the words.
    lets split on periods and commas as well. then strip the white spaces.
'''

result = re.split(r'([,.]|\s)', text)
result = [item for item in result if item.strip()]  # remove empty strings and white 
print(result)
