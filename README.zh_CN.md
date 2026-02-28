# README.zh\_CN.md

* en\_US [English](README.md)
* zh\_CN [简体中文](README.zh_CN.md)

# 嗡鸣器播放音频

Windows使用教程

1\.获取这些文件,git clone或从github下载压缩包

2\.烧录MCU文件夹下的.bin文件到单片机,目前支持Arduino UNO,STM32F103C6/C8,ESP32-S3(ESP32-S3效果最好),推荐Arduino IDE

3\.将嗡鸣器连接到数字引脚10,11与12,13各一个

4.cd到win目录,pip install -r requirements.txt安装所需的库

5.python main.py \[串口] \[波特率] \[MID文件](例：python main.py COM3 115200 main.mid)



Linux使用教程

1.获取这些文件,git clone或从github下载压缩包

2.烧录MCU文件夹下的.bin文件到单片机,目前支持Arduino UNO,STM32F103C6/C8,ESP32-S3(ESP32-S3效果最好),推荐Arduino IDE

3.将嗡鸣器连接到数字引脚10,11与12,13各一个

4.cd到win目录,pip install -r requirements.txt安装所需的库

5.python main.py \[串口] \[波特率] \[MID文件](例：python main.py /dev/ttyUSB0 115200 main.mid)



