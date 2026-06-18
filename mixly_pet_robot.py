import machine
import time

# ========== 四肢 ASCII 编号定义 ==========
# Left Front Leg  左前腿: 'A' = ASCII 65
# Right Front Leg 右前腿: 'B' = ASCII 66
# Left Rear Leg   左后腿: 'C' = ASCII 67
# Right Rear Leg  右后腿: 'D' = ASCII 68
# ==========================================

# ---------- 舵机初始化 ----------
# servo1 = 左前腿  servo2 = 右前腿
# servo3 = 左后腿  servo4 = 右后腿

# ---------- 已有动作函数 ----------

def GO():
    # 前进
    pass

def back():
    # 后退
    pass

def lift():
    # 抬起
    pass

def right():
    # 右转
    pass

def 踢下():
    # 踢下
    pass

# ---------- 四肢预留函数（按 ASCII 编号） ----------

def left_front_leg():
    # 左前腿动作 ASCII 'A' (65) — 预留
    pass

def right_front_leg():
    # 右前腿动作 ASCII 'B' (66) — 预留
    pass

def left_rear_leg():
    # 左后腿动作 ASCII 'C' (67) — 预留
    pass

def right_rear_leg():
    # 右后腿动作 ASCII 'D' (68) — 预留
    pass

# ---------- 全局变量 ----------

global date
global cmd

date = ''
cmd = ''

uart1 = machine.UART(1, tx=8, rx=9, baudrate=9600)
time.sleep(5)

# ---------- 主循环 ----------

while True:
    date = uart1.read()
    if date:
        cmd = chr(date[0])
        print(cmd)

    # ---------- 已有指令 ----------

    if cmd == '2':          # ASCII 50 — 前进
        print('Mixly')
        GO()
        cmd = ''

    if cmd == '3':          # ASCII 51 — 后退
        back()
        cmd = ''

    if cmd == '4':          # ASCII 52 — 抬起
        lift()
        cmd = ''

    if cmd == '5':          # ASCII 53 — 右转
        right()
        cmd = ''

    if cmd == '6':          # ASCII 54 — 踢下
        踢下()
        cmd = ''

    # ---------- 四肢预留指令 ----------

    if cmd == 'A':          # ASCII 65 — 左前腿
        left_front_leg()
        cmd = ''

    if cmd == 'B':          # ASCII 66 — 右前腿
        right_front_leg()
        cmd = ''

    if cmd == 'C':          # ASCII 67 — 左后腿
        left_rear_leg()
        cmd = ''

    if cmd == 'D':          # ASCII 68 — 右后腿
        right_rear_leg()
        cmd = ''
