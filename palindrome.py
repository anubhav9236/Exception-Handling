print("palindrome numbers from 100 to 500 are:")
for num in range(100,501):
    if str(num)==str(num)[::-1]:
        print(num,end=" ")