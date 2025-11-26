s = "abcabcbb"
a = "" 
dict1 = {}
for i in range (len(s)):
    for j in s[i:]:       
     if j not in a:
        a += j
    else:
        dict1[a] = len(a)
        a = ""
        break
print(max(dict1.values()))