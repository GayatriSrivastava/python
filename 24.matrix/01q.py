marks = [
    [10,40,50],
    [50,60,70],
    [80,90,100]
]

# print("avg of line 1", (marks[0][0]+marks[0][1]+marks[0][2])/3)
# print("avg of line 2", (marks[1][0]+marks[1][1]+marks[1][2])/3)
# print("avg of line 3", (marks[2][0]+marks[2][1]+marks[2][2])/3)

# to print normal matrix
# for i in range(len(marks)):
#     for j in range(len(marks[i])):
#         print(marks[i][j],end=" ")
#     print()



for i in range(len(marks)):#coloumn ka loop hai
    for j in range(len(marks[i])):#row ka loop hai
        print(marks[j][i],end=" ")
    print()

matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for i in range(len(matrix)):
    for j in range(len (matrix[i])):
        if matrix[i]==3:
            