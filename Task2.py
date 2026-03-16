#Task 2

#create a dictionary
dict = {
        "01/03/26":7200,
        "02/03/26":3600,
        "03/03/26":5000,
        "04/03/26":2500
    }
def trend_analyzer(dict1):
    #calculate average price
    total = 0
    num = 0

    for i in dict1.values():
        total += i
        num += 1
    average = total/num
    print(average)

    #identify volatile days
    ans = []
    for key,value in dict.items():
        if value >= average*1.05:
            vol = "Volatile"
        elif value <= average*0.95:
            vol = "Volatile"
        else:
            vol = "Normal"
        #store result in list of tuples
        ans.append((key,vol))
    
    return ans
            

result = trend_analyzer(dict)
print(result)