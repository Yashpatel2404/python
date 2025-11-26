def roman_to_int(s):
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
              'C': 100, 'D': 500, 'M': 1000}
    
    total = 0
    for i in range(len(s)):
        # If this is not the last character and the next character is bigger, subtract
        if i < len(s) - 1 and values[s[i]] < values[s[i + 1]]:
            total -= values[s[i]]
        else:
            total += values[s[i]]
    return total

# Example usage
roman = input("Enter a Roman numeral: ").upper()
print("Integer value:", roman_to_int(roman))
