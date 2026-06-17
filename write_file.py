#任务1：在一个新的名字为“poem.txt"的文件里，写入以下内容：
#我欲乘风归去
#又恐琼楼玉宇
#高处不胜寒
with open("poen.txt", "w", encoding="utf-8") as f:
    f.write("我欲乘风归去,\n又恐琼楼玉宇,\n高处不胜寒。\n")



#任务2：在上面的"open.txt"文件结尾处加上：
#起舞弄清影
#何似在人间
with open("poen.txt", "a", encoding="utf-8") as f:
    f.write("起舞弄清影\n")
    f.write("何似在人间。")