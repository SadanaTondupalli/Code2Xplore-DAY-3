section="J"                      
marks=[95, 82, 67, 45, 30]           

valid=0
fail=0

for m in marks:
    if m<0 or m>100:
        print(m,"Invalid")

    else:
        if section=="J":
            m=m+7
            if m>100:
                m=100

        if m>=90:
            print(m,"Excellent")
            valid=valid+1

        elif m>=75:
            print(m,"Very Good")
            valid=valid+1

        elif m>=60:
            print(m,"Good")
            valid=valid+1

        elif m>=40:
            print(m,"Average")
            valid=valid+1

        else:
            print(m,"Fail")
            valid=valid+1
            fail=fail+1

print("Total Valid Students:",valid)
print("Total Failed Students:",fail)

