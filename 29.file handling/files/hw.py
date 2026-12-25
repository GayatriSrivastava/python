# # #q1
# # file=open("students.txt","w")
# # file.write("Gayatri")
# # file.close()

# # #q2
# # file=open("message.txt","r")
# # print(file.read())
# # file.close()

# #q3
# file=open("subjects.txt","r")
# print(file.readline(),end="")
# print(file.readline(),end="")
# file.close()

# #q4
# file=open("colors.txt","r")
# print(file.readlines())
# file.close()

# #q5
# file=open("students.txt","a")
# file.write("Amit\n")
# file.close()

# #q6
# with open("notes.txt","r") as file:
#     lines=file.readlines()
#     print("Total lines:",len(lines))

# #q7
# with open("story.txt","r") as file:
#     words=file.read().split()
#     print("Total words:",len(words))

#q8
with open("marks.txt","r") as file:
    marks=file.readlines()
total=0
for mark in marks:
    total=total+int(mark)
print("Total:",total)
print("Average:",total/len(marks))

# #q9
# with open("source.txt","r") as source:
#     data=source.read()

# with open("destination.txt","w") as destination:
#     destination.write(data)

# #q10
# with open("../data/marks.txt","r") as file:
#     print(file.read(),end="")

#q11
# with open("numbers.txt","r") as file:
#     numbers=file.readlines()
# even=open("even.txt","w")
# odd=open("odd.txt","w")
# for line in numbers:
#     num=int(line)
#     if num%2==0:
#         even.write(str(num)+"\n")
#     else:
#         odd.write(str(num)+"\n")
# even.close()
# odd.close()

# #q12
# with open("raw.txt","r") as file:
#     lines=file.readlines()
# with open("clean.txt","w") as file:
#     for line in lines:
#         if line.strip():
#             file.write(line.strip()+"\n")

# #q13
# with open("message.txt","r") as file:
#     words=file.read().lower().split()
# search_word="python"
# count=words.count(search_word)
# print("Occurrences:",count)

# #q14
# with open("marks.txt","r") as file:
#     lines=file.readlines()
# with open("result.txt","w") as file:
#     for line in lines:
#         if line.strip():
#             name,mark=line.split()
#             if int(mark)>=40:
#                 file.write(name+" Pass\n")
#             else:
#                 file.write(name+" Fail\n")

# #q15
# message="Day 2: Learned file handling"
# with open("diary.txt","a+") as file:
#     file.seek(0)
#     data=file.read()
#     if data and not data.endswith("\n"):
#         file.write("\n")
#     file.write(message+"\n") 