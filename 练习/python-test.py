# -*- coding: utf-8 -*-
print ("hello！")            #""内是字符串
print ('I am from','未来的你')             #可以用“，”连接字符串，输出一个空格
print ('未来你将会开启一段新的人生')                    
print ('离开工地','没有应酬和',8+1,'文化','不用听领导画饼，遵从自己内心的想法活着')         #综合效果
print ('首先，告诉我你的梦想！')
梦想=input("请输入你的梦想：")            #input() 里写上提示语，别人运行才知道要输什么
print ("加油！",梦想)              #输入你的梦想，出一个名字，回复hello！名字

###########if语句#############

age = 26                    #= 赋值：把 26 装进 age；== 只是比较，问一句不改变任何东西
if age <= 30:
    print ('现在正是学习的时候')
else:
    print ('你已是三十岁老登')

###########搞清转义符##########
print ('I\'m Rabin')              #转义符\,把' 变成字符串
print ('我\t是\tRabin')           #制表符\t
print ('我\\是\\Rabin')           #转义转义符变成纯符号
print ('我\n是\nRabin')           #换行符\n
print (r'我\n是\nRabin')          #r''直接把引号里的转义符失效

##数据一般都是通过把文本转化为可以让计算机编译的Unicode，然后编译为UTF-8作为存储的数据###
print ('钙片儿'.encode('utf-8'))                                  #字符串 → 字节（UTF-8）：点号取方法，不是直接接括号
print (b'\xe9\x92\x99\xe7\x89\x87\xe5\x84\xbf'.decode('utf-8'))    #字节 → 字符串：decode 又变回文字
print (len('钙片儿'))                                               #数字符数
print (len(b'\xe9\x92\x99\xe7\x89\x87\xe5\x84\xbf'))               #“钙片儿”的Utf-8编码的字节数为9
print ("钙片儿在%s游戏中，陨命%d次，boos初见杀概率为%.2f" % ('影之刃零',83,0.9))
print ("钙片儿在{0}游戏中，殒命{1}次，boss初见杀概率为{2:.2f}".format('影之刃零',83,0.9))
##列表list
soulslikegames=['只狼','艾尔登法环','仁王2','黑神话','影之刃零']
print (soulslikegames)                                                  #通关的魂游集合
len (soulslikegames)                                                    #数一下个数
print (soulslikegames[0])                                               #第一个魂游
print (soulslikegames[4])                                               #最后一个魂游
print (soulslikegames[-1])                                              #最后一个魂游的另一种写法
soulslikegames.append('仁王3')                                          #增加一个元素
print (soulslikegames[5])                                               #输出新的元素
soulslikegames.insert(6,'鸣潮')                                         #新增一个元素
print (soulslikegames)
soulslikegames.pop(2)                                                   #删除指定元素
print (soulslikegames)

#########
height = 1.75
weight = 80.5

bmi = weight/(height**height)

if bmi<=18.5:
    print ('过轻')
elif bmi>18.5 and bmi<=25:
    print ('正常')
elif bmi>25 and bmi<= 28:
    print ('过重')
elif bmi>28 and bmi<=32:
    print ('肥胖')
else :
   print ('严重肥胖') 

##################################################
games = ['绝区零']
match games:
    case ['绝区零']:
        print('依旧果冻人，依旧物理引擎') 
    case ['绝区零', game1, *game]:
        print('绝区零糕手' +','+ game1 + ', ' + ', '.join(game))
    case ['绝区零', '鸣潮', '碧蓝航线']:
        print('超级老涩批')
    case _:
        print('成分有点复杂.')

######################################################
老婆=['守岸人','爱弥斯','千咲']
for x in 老婆:
    print ("我想留在%s身边，从过去一同迈向明天！"%(x))
