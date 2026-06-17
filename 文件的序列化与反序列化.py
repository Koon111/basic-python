#默认情况下，对象是无法写入文件中，若想写入，必须序列化操作
#两种方式
#dumps()

#1.创建一个文件
# fp=open('text1.txt','w')
#2.创建一个列表
# list=['zs','ls','ww']
#引入json
# import json
#序列化
# names=json.dumps(list)
# print(names)
# print(type(names))
#写入
# fp.write(names)
#我们在使用scrapy框架时，该框架会返回一个对象，就使用json.dumps将其写入文件中


# #dump
# #1.创建一个文件
# fp=open('text2.txt','w')
# #2.列表
# list=['niiu','shaoo','kunn']
# #3.引入
# import json
# json.dump(list,fp)
# fp.close()

#反序列化
# fp=open('text1.txt','r')
# content=fp.read()
# print(content)
# print(type(content))
# #loads
# import json
# result = json.loads(content)
# print(result)
# print(type(result))


#load
fp=open('text1.txt','r')
import json
result=json.load(fp)
print(result)
print(type(result))
fp.close