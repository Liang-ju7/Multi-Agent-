import machine
import time

# ============================================================
# 桌宠机器人 MicroPython 完整代码
# 四肢 ASCII 编号:
#   左前腿 Left Front  'A' = 65
#   右前腿 Right Front 'B' = 66
#   左后腿 Left Rear   'C' = 67
#   右后腿 Right Rear  'D' = 68
# ============================================================

# ---------- 舵机工具函数 ----------

def set_servo(pwm, angle):
    """angle: 0~180 度"""
    pulse = 500 + int(angle / 180 * 2000)   # 500us ~ 2500us
    duty  = int(pulse / 20000 * 65535)
    pwm.duty_u16(duty)

# ---------- 舵机引脚初始化 ----------
#   s1  左前腿髋 (Left  Front Hip)   Pin 2
#   s2  左前腿膝 (Left  Front Knee)  Pin 4
#   s3  右前腿髋 (Right Front Hip)   Pin 5
#   s4  右前腿膝 (Right Front Knee)  Pin 18
#   s5  左后腿髋 (Left  Rear  Hip)   Pin 19
#   s6  左后腿膝 (Left  Rear  Knee)  Pin 21
#   s7  右后腿髋 (Right Rear  Hip)   Pin 22
#   s8  右后腿膝 (Right Rear  Knee)  Pin 23

s1 = machine.PWM(machine.Pin(2),  freq=50)
s2 = machine.PWM(machine.Pin(4),  freq=50)
s3 = machine.PWM(machine.Pin(5),  freq=50)
s4 = machine.PWM(machine.Pin(18), freq=50)
s5 = machine.PWM(machine.Pin(19), freq=50)
s6 = machine.PWM(machine.Pin(21), freq=50)
s7 = machine.PWM(machine.Pin(22), freq=50)
s8 = machine.PWM(machine.Pin(23), freq=50)

# ---------- 基础姿态 ----------

def stand():
    """标准站立姿态，所有舵机归中"""
    set_servo(s1, 90); set_servo(s2, 90)
    set_servo(s3, 90); set_servo(s4, 90)
    set_servo(s5, 90); set_servo(s6, 90)
    set_servo(s7, 90); set_servo(s8, 90)
    time.sleep_ms(300)

# ---------- 已有动作函数 ----------

def GO():
    """前进：对角步态 (LF+RR → RF+LR)"""
    # 第一步：抬起左前+右后，向前摆
    set_servo(s2, 60);  set_servo(s8, 60)   # 抬膝
    time.sleep_ms(150)
    set_servo(s1, 60);  set_servo(s7, 60)   # 髋前摆
    time.sleep_ms(150)
    set_servo(s2, 90);  set_servo(s8, 90)   # 落地
    time.sleep_ms(150)
    # 推进：右前+左后髋后蹬
    set_servo(s3, 120); set_servo(s5, 120)
    set_servo(s1, 90);  set_servo(s7, 90)
    time.sleep_ms(150)
    # 第二步：抬起右前+左后，向前摆
    set_servo(s4, 60);  set_servo(s6, 60)   # 抬膝
    time.sleep_ms(150)
    set_servo(s3, 60);  set_servo(s5, 60)   # 髋前摆
    time.sleep_ms(150)
    set_servo(s4, 90);  set_servo(s6, 90)   # 落地
    time.sleep_ms(150)
    # 推进：左前+右后髋后蹬
    set_servo(s1, 120); set_servo(s7, 120)
    set_servo(s3, 90);  set_servo(s5, 90)
    time.sleep_ms(150)
    stand()

def back():
    """后退：与前进步态相反"""
    # 第一步：抬起左前+右后，向后摆
    set_servo(s2, 60);  set_servo(s8, 60)
    time.sleep_ms(150)
    set_servo(s1, 120); set_servo(s7, 120)  # 髋后摆
    time.sleep_ms(150)
    set_servo(s2, 90);  set_servo(s8, 90)
    time.sleep_ms(150)
    set_servo(s3, 60);  set_servo(s5, 60)
    set_servo(s1, 90);  set_servo(s7, 90)
    time.sleep_ms(150)
    # 第二步：抬起右前+左后，向后摆
    set_servo(s4, 60);  set_servo(s6, 60)
    time.sleep_ms(150)
    set_servo(s3, 120); set_servo(s5, 120)
    time.sleep_ms(150)
    set_servo(s4, 90);  set_servo(s6, 90)
    time.sleep_ms(150)
    set_servo(s1, 60);  set_servo(s7, 60)
    set_servo(s3, 90);  set_servo(s5, 90)
    time.sleep_ms(150)
    stand()

def lift():
    """抬起前腿（求抱/打招呼）"""
    set_servo(s2, 45);  set_servo(s4, 45)   # 前腿膝关节抬高
    set_servo(s1, 60);  set_servo(s3, 60)   # 前腿髋关节前伸
    time.sleep_ms(500)
    set_servo(s1, 120); set_servo(s3, 120)  # 前腿摇摆
    time.sleep_ms(300)
    set_servo(s1, 60);  set_servo(s3, 60)
    time.sleep_ms(300)
    stand()

def right():
    """右转"""
    # 左侧腿前进、右侧腿后退
    set_servo(s2, 60);  set_servo(s6, 60)   # 左侧抬膝
    time.sleep_ms(150)
    set_servo(s1, 60);  set_servo(s5, 60)   # 左侧前摆
    time.sleep_ms(150)
    set_servo(s2, 90);  set_servo(s6, 90)
    time.sleep_ms(150)
    set_servo(s4, 60);  set_servo(s8, 60)   # 右侧抬膝
    time.sleep_ms(150)
    set_servo(s3, 120); set_servo(s7, 120)  # 右侧后摆
    time.sleep_ms(150)
    set_servo(s4, 90);  set_servo(s8, 90)
    time.sleep_ms(150)
    stand()

def left():
    """左转"""
    # 右侧腿前进、左侧腿后退
    set_servo(s4, 60);  set_servo(s8, 60)   # 右侧抬膝
    time.sleep_ms(150)
    set_servo(s3, 60);  set_servo(s7, 60)   # 右侧前摆
    time.sleep_ms(150)
    set_servo(s4, 90);  set_servo(s8, 90)
    time.sleep_ms(150)
    set_servo(s2, 60);  set_servo(s6, 60)   # 左侧抬膝
    time.sleep_ms(150)
    set_servo(s1, 120); set_servo(s5, 120)  # 左侧后摆
    time.sleep_ms(150)
    set_servo(s2, 90);  set_servo(s6, 90)
    time.sleep_ms(150)
    stand()

def 踢下():
    """右前腿踢出"""
    set_servo(s4, 45)   # 右前膝抬高
    time.sleep_ms(200)
    set_servo(s3, 60)   # 髋前伸
    time.sleep_ms(200)
    set_servo(s4, 135)  # 膝关节快速踢出
    time.sleep_ms(150)
    stand()

# ---------- 四肢预留函数（ASCII 编号 A/B/C/D） ----------

def left_front_leg():
    """左前腿单独动作  'A' = ASCII 65"""
    set_servo(s2, 45)   # 膝抬起
    time.sleep_ms(200)
    set_servo(s1, 60)   # 髋前摆
    time.sleep_ms(200)
    set_servo(s1, 120)  # 髋后摆
    time.sleep_ms(200)
    set_servo(s1, 90); set_servo(s2, 90)
    time.sleep_ms(200)

def right_front_leg():
    """右前腿单独动作  'B' = ASCII 66"""
    set_servo(s4, 45)
    time.sleep_ms(200)
    set_servo(s3, 60)
    time.sleep_ms(200)
    set_servo(s3, 120)
    time.sleep_ms(200)
    set_servo(s3, 90); set_servo(s4, 90)
    time.sleep_ms(200)

def left_rear_leg():
    """左后腿单独动作  'C' = ASCII 67"""
    set_servo(s6, 45)
    time.sleep_ms(200)
    set_servo(s5, 60)
    time.sleep_ms(200)
    set_servo(s5, 120)
    time.sleep_ms(200)
    set_servo(s5, 90); set_servo(s6, 90)
    time.sleep_ms(200)

def right_rear_leg():
    """右后腿单独动作  'D' = ASCII 68"""
    set_servo(s8, 45)
    time.sleep_ms(200)
    set_servo(s7, 60)
    time.sleep_ms(200)
    set_servo(s7, 120)
    time.sleep_ms(200)
    set_servo(s7, 90); set_servo(s8, 90)
    time.sleep_ms(200)

# ---------- 全局变量 ----------

global date
global cmd

date = ''
cmd  = ''

# ---------- UART 初始化 ----------
uart1 = machine.UART(1, tx=8, rx=9, baudrate=9600)
stand()         # 上电后先站立
time.sleep(5)

# ---------- 主循环 ----------
while True:
    date = uart1.read()
    if date:
        cmd = chr(date[0])
        print(cmd)

    # --- 已有指令（数字字符）---

    if cmd == '2':          # ASCII 50  前进
        print('Mixly')
        GO()
        cmd = ''
        print('Mixly')

    if cmd == '3':          # ASCII 51  后退
        back()
        cmd = ''

    if cmd == '4':          # ASCII 52  抬腿
        lift()
        cmd = ''

    if cmd == '5':          # ASCII 53  右转
        right()
        cmd = ''

    if cmd == '6':          # ASCII 54  踢下
        踢下()
        cmd = ''

    if cmd == '7':          # ASCII 55  左转
        left()
        cmd = ''

    if cmd == '8':          # ASCII 56  站立归中
        stand()
        cmd = ''

    # --- 四肢预留指令（字母字符）---

    if cmd == 'A':          # ASCII 65  左前腿
        left_front_leg()
        cmd = ''

    if cmd == 'B':          # ASCII 66  右前腿
        right_front_leg()
        cmd = ''

    if cmd == 'C':          # ASCII 67  左后腿
        left_rear_leg()
        cmd = ''

    if cmd == 'D':          # ASCII 68  右后腿
        right_rear_leg()
        cmd = ''
