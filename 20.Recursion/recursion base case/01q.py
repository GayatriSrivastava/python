def counter_fun(count):
    count=count+1
    if(count==5):
        return count
    counter_fun(count)
    return counter_fun(count) #{agar idhar return nhi likhenge toh none ayega}
print(counter_fun(1))