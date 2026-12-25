dict1={"category":"fashion", "charges":2000}
dict2={"category":"fashion", "charges":3000}
dict3={"category":"electronics", "charges":4000}
dict4={"category":"electronics", "charges":2000}
dict5={"category":"grocery", "charges":1000}
dict6={"category":"grocery", "charges":3000}
sum_fash=0
sum_elec=0
sum_groc=0
for i in (dict1, dict2, dict3, dict4, dict5, dict6):
    if i["category"]=="fashion":
        sum_fash+=i["charges"]  

    if i["category"]=="electronics":
        sum_elec+=i["charges"]
        print("Total charges for electronics:", sum_elec)                   
    if i["category"]=="grocery":
        sum_groc+=i["charges"]
        print("Total charges for grocery:", sum_groc)
print({
    "fashion": sum_fash,
    "electronics": sum_elec,
    "grocery": sum_groc
})