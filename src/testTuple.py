string = ("(5.1, 2.7), (3.4, 6.7), (1.1, 2.6)")


newString = string.split(",")
length = len(newString)

for i in range(length -1): 
    
    tuple = (float(newString[i].strip(" ()")), float(newString[i+1].strip(" ()")))

    print(tuple)
