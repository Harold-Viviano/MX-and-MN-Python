largest = None
smallest = None

while True:
    num = input("Enter a number: ")
    if num == "done":
        break
    
    try:
        int_num = int(num)
    except:
        print("Invalid input") 
        
    #the smallest variable
    if smallest is None:
        smallest = int_num
    elif int_num < smallest:
        smallest = int_num
        
    #the largest variable
    if largest is None:
        largest = int_num
    elif int_num > largest:
        largest = int_num

#Print results
print("Maximum is", largest)
print("Minimum is", smallest)