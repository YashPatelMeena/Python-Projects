str1 = "Hello world\n"
str2 ='Hi world'
str3 = '''Hey world''' 

#print(str1,str2,str3)

#print(str1[6]) 
#print(str2[-1])

print(str1[:4])
print(str1[3:])
print(str2[:])

str4 = "hello"
str5 = "world"
print(str4 + str5)
print(str4*3)

x= 10
s1  = "hello"
s2 = "yash"
print("i have %d rupess"%(x))
print("%s this is %s"%(s1,s2))

str=s1.capitalize()
print(str)

print(str.count('l'))

string = "I am a software Engineer"
s=string.lower()
print(s)

s=string.upper()
print(s)

s=string.replace("software","civil")
print(s)

print("y" in string)
print("e" not in string)

del string
print(string)
