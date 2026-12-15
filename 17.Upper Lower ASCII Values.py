l = ['A','B','C','$','D','E','Y','Z']
for i in  l:
    if 65 <= ord(i) <= 90:
        print(chr(ord(i) + 32))
    elif 97 <= ord(i) <= 122:
        print(chr(ord(i) - 32))
    else:
        print(i)

