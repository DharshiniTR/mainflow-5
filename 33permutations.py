def permute(s, path=""):
    if not s:
        print(path)
        return
    for i in range(len(s)):
        permute(s[:i] + s[i+1:], path + s[i])

# Example usage:
input_string = "ABC"
permute(input_string)
