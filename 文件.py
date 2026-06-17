#写
fp=open('text.txt','w')
fp.write('hello')
#添加
fp=open('text.txt','a')
fp.write('i am here\n'*5)
#关文件
fp.close()
#读
fp=open('text.txt','r')
#content=fp.read()
#print(content)
#默认情况下，read是一字节一字节的读，效率不高

#content=fp.readline()
#print(content)
#readline只能读取一行

content=fp.readlines()
print(content)
#读取多行，返回的是一个列表
#列表中的元素是一行一行的数据