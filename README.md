# README.zh\_CN.md

* en\_US [English](README.md)
* zh\_CN [简体中文](README.zh_CN.md)

# Buzzer Audio Player


Windows Setup

1.Get the files: git clone this repo or download the ZIP from GitHub.

2.Flash the MCU: Burn the .bin file from the MCU folder to your board. Supports Arduino UNO, STM32F103C6/C8, and ESP32-S3(S3 recommended for best results). Arduino IDE is preferred.

3.Wiring: Connect buzzers to digital pins 10, 11 and 12, 13 respectively.

4.Install Reqs: cd to the win directory and run pip install -r requirements.txt.

5.Run: python main.py [Port] [Baud] [MID_File](e.g., python main.py COM3 115200 main.mid)


Linux Setup

1.Get the files: git clone or download the source code.

2.Flash the MCU: Upload the firmware from the MCU folder. (UNO / STM32 / ESP32-S3 supported).

3.Wiring: Same as Windows—connect buzzers to pins 10, 11 and 12, 13.

4.Install Reqs: Run pip install -r requirements.txt in the project folder.

5.Run: python main.py [Port] [Baud] [MID_File](e.g., python main.py /dev/ttyUSB0 115200 main.mid)
