s = "pyhton"                #string are immutable in python so we can not change the original string
print(id(s))               
s = s + "3"                 #when adding 3 pytho creates a new string 
print(id(s))                #that's why the id() value changes