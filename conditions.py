mood_index=int(input("对象今天的心情指数为："))
if mood_index>=60:
    print("去吧，今晚可以打游戏")
else:
    print("额哦，为了自己小命儿，还是别打了")
 #嵌套条件语句
is_at_home=True
mood_index=70
if mood_index>=60:
     if is_at_home:
         print("放弃游戏，今晚在家")
     else:
         print("随便打！")
