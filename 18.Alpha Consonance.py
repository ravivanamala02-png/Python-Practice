'''ch = 'i'
if 'A' <= ch <= 'Z' or 'a' <= ch <= 'z':
    if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
        print('vowels')
    else:
        print('consonants')
else:
    print('special character')'''

n = 10
match n:
    case 5:
        print('hi')
    case 10:
        print('hello')
    case 15:
        print('good')
    case _:
        print('bad')



match n:
    case 5 | 10 | 15 :
        print('hi')
    case 20 |  25 | 30:
        print('hello')
    case _:
        print('bad')