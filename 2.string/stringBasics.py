#string length
name1 = "Nisha"
name2 = "Mandal"
final_str = name1 + " " + name2
print(final_str)
print(len(final_str))

print("Hello, this is Nisha Mandal. \nCurrently I'm in 3rd year, pursuing my btech in CS at UMIT")

# slicing
print(name1[0:4]) #where 0 is inclusive and 4 is exclusive means 0-3 is included

#Zero indexing -> from 0
#negative indexing from right side -1
print(name1[-4:-1]) #here as well -1 is excluded
print(name1[-4:])
print(name1[:-1])