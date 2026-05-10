a, b = map(int, input().strip().split(' '))
num = a + b
print(f"{a} + {b} = {num}")

str1, str2 = input().strip().split(' ')
print(f"{str1}{str2}")

str = input()
for char in str:
    print(char)

c = int(input())

if c%2==0 :
    print(f"{c} is even")
else:
    print(f"{c} is odd")

def solution(my_string, overwrite_string, s):
    front = my_string[:s]
    back = my_string[s + len(overwrite_string):]
    answer = front + overwrite_string + back
    
    return answer
