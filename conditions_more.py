#BMI=体重/(身高**2）
weight=float(input("请输入您的体重(kg):"))
height=float(input("请输入您的身高(m):"))
BMI=weight/(height**2)
print("您的BMI值为"+str(BMI))
if BMI<=18.5:
    print("此BMI值属于偏瘦范围。")
elif  18.5<BMI<=25:
    print("此BMI值属于正常范围。")
elif 25<BMI<=30:
    print("此BMI值属于偏胖范围。")
else:
    print("此BMI值属于肥胖范围。")