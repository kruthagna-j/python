name = "Kruthagna"

nameshort = name[0:5]   
print(nameshort)
#Output: Kruth          # starts from index 0 all the way to index 5 excluding index 5



character1 = name[1:3]
print(character1)
# Output:
#ru
#ru


print(name[-4:-1])          
print(name[5:8])        
# Output:               # for both the starting index is included, but the ending index is excluded
# agn
# agn




print(name[0:3])        #(length - 1)
print(name[:3])         # here it starts from 0 and continues until index 2
#Output: 
# Kru
# Kru


print(name[1:])         #(total length)
print(name[1:9])        # here it starts from 1 and continues till last index
# Output:
# ruthagna
# ruthagna