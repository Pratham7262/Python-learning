string = input("Enter a string: ")
string2 = ""
for i in range(len(string)-1, -1, -1):
    string2 += string[i]
if string == string2:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")