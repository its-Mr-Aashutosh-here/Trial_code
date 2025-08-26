t = int(input())   

for _ in range(t):
    n = int(input())       
    a = input().strip()     
    m = int(input())        
    b = input().strip()     
    c = input().strip()     

    
    for i in range(m):
        if c[i] == 'V':     
            a = b[i] + a
        else:               
            a = a + b[i]

    print(a)
   