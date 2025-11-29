# ASSIGNMENT...
# List of items
# my_list = ["mummy", "hannah", "murder for a jar of red rum",
#            "mom", "seagull", "tomato", "no lemon, no melon", 
#            "some men interpret nine memos", "madam"]


word = ["mummy", 
        "hannah", 
        "murder for a jar of red rum",
        "mom", 
        "seagull", 
        "tomato", 
        "no lemon, no melon", 
        "some men interpret nine memos", 
        "madam"
]

for names in word:

    if names == names[::-1]:
        print(f"{names}: Is a palindrome!")
    else:
      print(f"{names}: Not a palindrome!")