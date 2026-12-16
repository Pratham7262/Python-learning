# Example: "my name is chirag singh" -> "hg nisg ar ihcsie manym"
# Example: "my name is chirag singh" -> "ym eman si garihc hgnis"
string = "my name is chirag singh"
string2 = ""
spacePosArr = []
# Positions of spaces: [2, 7, 10, 17]
for i in range(len(string)):
    if string[i] == " ":
        spacePosArr.append(i)
for i in range(len(string)-1, -1, -1):
    if string[i] == " ":
        continue
    string2 += string[i]
for i in spacePosArr:
    string2 = string2[:i] + " " + string2[i:]
print("Reversed string with spaces preserved:", string2)


text = "my name is chirag singh"
chars = list(text)

left, right = 0, len(chars) - 1

while left < right:
    if chars[left] == " ":
        left += 1
    elif chars[right] == " ":
        right -= 1
    else:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1

result = "".join(chars)
print("Reversed string with spaces preserved:", result)