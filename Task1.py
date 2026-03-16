#Task 1

#create a list
my_list = [" 23.5 ","low"," 45.0","HIGH ","30.2"]
list1 =[]


#strip whitespaces and convert all strings to lowercase
for i in my_list:
    list = i.strip().lower()
    print(list)

    #identify which values are numbers and store them in a new list as float
    try:
       x = float(list)
       list1.append(x)
    except ValueError:
       pass

print("Numeric Value List: ",list1)