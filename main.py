def test():
    print("Hello world")

def findSmallestMissingPositive(orderNumbers):
    # Write your code here
    # print(dir(orderNumbers))
    
    positive=0
    
    for i, value in enumerate(orderNumbers):
        
       should_continue=False
       while not should_continue:
        
            if value > 0:
        
                tmp_val = value        
                positive=value if value < positive else positive
                
                orderNumbers[i]=orderNumbers[-(i+1)]
                orderNumbers[-i+1]=positive
                
                
            else:
                should_continue=True
        
        
        
    # print(str(i), str(value), str(orderNumbers[i]))
    
    return 1 if positive == 0 else positive


if __name__ =="__main__":
    orderNumbers_count = int(input().strip())

    orderNumbers = []

    for _ in range(orderNumbers_count):
        orderNumbers_item = int(input().strip())
        orderNumbers.append(orderNumbers_item)

    result = findSmallestMissingPositive(orderNumbers)

    print(result)