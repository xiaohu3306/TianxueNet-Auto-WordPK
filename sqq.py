import pyautogui
import time
import ctypes

# 强制程序识别系统真实缩放，防止坐标偏移
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except:
    pass

print("--- 屏幕坐标拾取器 ---")
print("1. 请把游戏窗口固定好，不要再移动。")
print("2. 请将鼠标移动到【题目白框】的 左上角，等 3 秒...")
time.sleep(4)
pos1 = pyautogui.position()
print(f"✅ 已记录左上角: {pos1}")

print("\n3. 请移动到【题目白框】的 右下角，等 3 秒...")
time.sleep(4)
pos2 = pyautogui.position()
print(f"✅ 已记录右下角: {pos2}")

print("\n" + "="*30)
print("请复制下面这两行配置到主脚本中：")
print(f"SCAN_REGION = ({pos1.x}, {pos1.y}, {pos2.x}, {pos2.y})")
print("="*30)