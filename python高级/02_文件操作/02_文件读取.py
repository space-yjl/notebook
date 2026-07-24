"""
文件读取常用模式
file = open (文件路径, 模式, 编码方式 = utf-8)
file.close()

常用模式
with open(文件路径, 模式, 编码方式 = utf-8) as file:

模式代表
r: 只读 w: 只写 a: 追加 rb: 二进制文件 wb: 二进制文件 ab: 二进制追加
注意不带b 也就是非二进制操作 只能读取纯文本 不能读取二进制文件
"""
with open('文本示例.txt', 'r', encoding='utf-8')as file:
    with open('文本示例_copy.txt', 'w', encoding='utf-8')as file_copy:
        for line in file:
            file_copy.write(line)
    print(file.read())

#图片
with open('示例图片.jpg', 'rb')as file:
    with open('示例图片_copy.jpg', 'wb')as file_copy:
        for line in file:
            file_copy.write(line)