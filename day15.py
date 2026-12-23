print("=====WORD COUNTER APPLICATION =====")
text= input("Enter a paragraph:")
words = text.split()
characters= len(text)
characters_without_spaces = len(text.replace("",""))
sentences=text.count(".")+ text.count("!")+text.count("?")
print("\n=====TEXT ANALYSIS")
print("Total Words:",len(words))
print("Total Characters:",characters)
print("Characters without spaces:",characters_without_spaces)
print("Total Sentences:",sentences)
if len(words)> 0:
  print("Average words length:",
        round(characters_without_spaces / len(words),2))
else:
  print("No words entered.")
  print("\nThank you for using Words Counter!)
