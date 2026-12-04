import sys
input = sys.stdin.readline

A = int(input())
B= input().strip()
C = int(input())

number = A+int(B)-C
string = (10 ** len(B)) * A + int(B) - C 

print(number)
print(string)
