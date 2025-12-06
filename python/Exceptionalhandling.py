# try:
#     a=int("10")
#     print(a)
# except:
#     print("enter proper vale")
# else:
#     print("no any errors")

# try:
#     a=10
#     b=200
#     c=a=b
#     d="sai"
#     print(d)
# except ValueError:
#     print("enter proper value")
# except TypeError:
#     print("enter proper data type")
# except NameError:
#     print("try to access name which are defined")
# else:
#     print("no any errors")
# finally:
#     print("finally executing")

#nested try:
try:
    a=int("123abc")
    b=0
    try:
        c=a/b
        print(c)
    except:
        print("enter proper values for denominator")
except:
    print("enter proper values")
    