#Q2

N = int(input())

for i in range(N):
    password = input()
    
    isStrong = True

    if len(password) < 8:
        isStrong = False
        
    isHaveUpper = False
    isHaveLower = False
    isHaveDigit = False
    
    for j in password:
        for num in range(10):
            if j == str(num):
                isHaveDigit = True

        if j >= 'A' and j <= 'Z':
            isHaveUpper = True

        if j >= 'a' and j <= 'z':
            isHaveLower = True

    isStrong = isStrong and isHaveDigit and isHaveUpper and isHaveLower 
    
    
    print('STRONG' if isStrong else 'WEAK')