def addDigits(num):
    while num>9:
        temp=0
        while num>0:
            temp+=num%10
            num//=10
        num=temp
    return num

  