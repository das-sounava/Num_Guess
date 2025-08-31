import random
import sys
try:
    while True:
        en=int(input(" Enter (1) to play \n Enter (0) to stop \n :"))
        print()
        if(en==1):
            attempts=1
            def RanNum():
                rnum=random.randint(1,100)
                return rnum
            def InNum():
                gnum=int(input())
                return gnum
            def Checker(l,r_num):
                if(l==r_num):
                    print("congratulation you guessed the correct number")
                    print("Total attempts : ",attempts)
                    return 1
                elif(l<r_num):
                    print("Too Low, Enter a Larger Number ")
                    return 0
                elif(l>r_num):
                    print("Too High, Enter a Smaller Number ")
                    return 0
            r_num=RanNum()
            print("guess the number from 1-100")
            while True:
                l = InNum()
                ck=Checker(l,r_num)
                if(ck==1):
                    break
                attempts+=1
        elif(en==0):
            print("Thank You For Playing")
            sys.exit(0)
except Exception as e:
    print("Error")