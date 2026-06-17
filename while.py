#while 条件A:
#  行动B
count=0
total=0
user_input=input("请输入数字:(完成所有数字输入后，请输入q结束)\n")
while  user_input != "q":
    num=float(user_input)
    total+=num
    count=count+1
    user_input=input("请输入数字:(完成所有数字输入后，请输入q结束)\n")
if count==0:
    ave=0
else:
    ave=total/count
print("所有数字的平均值为："+str(ave))
