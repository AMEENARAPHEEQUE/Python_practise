#Check if parentheses string is valid.​

def is_valid_parenthesis(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['} # Mapping of closing to opening parentheses very important for checking the validity of the parentheses
    
    for char in s:
        if char in "[ { (":
            stack.append(char)# If it's an opening parenthesis, push it onto the stack
        elif char in "]})":
            if not stack or stack[-1] != mapping[char]:#
                return False
            stack.pop()
    
    return not stack

s = input("Enter a string of parentheses: ")
print(is_valid_parenthesis(s))