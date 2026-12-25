def divide(c,*args, d=20,**kwargs):
    print(kwargs)
    print(args)
    return(args,kwargs,c+d)
print(divide(14,15,2,32,53,p=67))

      
    
    