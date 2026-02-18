import ssl
import os
import tkinter as tk
from PIL import ImageGrab
import numpy as np
import ctypes
import easyocr
from deep_translator import GoogleTranslator

# 1. 基础环境配置
ssl._create_default_https_context = ssl._create_unverified_context
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except:
    pass

# --- 配置区域 ---
# 请填入第一步获取的坐标
SCAN_REGION = (620, 209, 822, 261)
# 翻译框出现的位置 (X, Y)
DISPLAY_POS = (1100, 300)


class AutoTranslator:
    def __init__(self):
        self.root = tk.Tk()
        print("正在初始化 OCR 引擎...")
        self.reader = easyocr.Reader(['ch_sim', 'en'])

        # 准备两个翻译器
        self.en_to_zh = GoogleTranslator(source='en', target='zh-CN')
        self.zh_to_en = GoogleTranslator(source='zh-CN', target='en')

        self.last_text = ""

        # UI 窗口美化
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.9)
        self.root.geometry(f"400x200+{DISPLAY_POS[0]}+{DISPLAY_POS[1]}")

        self.label = tk.Label(self.root, text="🚀 正在等待题目...",
                              font=("微软雅黑", 16, "bold"), fg="#00FF00",
                              bg="#1A1A1A", wraplength=380, justify="left",
                              padx=15, pady=15)
        self.label.pack(expand=True, fill="both")

        # 增加手动拖动功能，如果挡住了可以随时拽走
        self.label.bind("<B1-Motion>", lambda e: self.root.geometry(f"+{e.x_root}+{e.y_root}"))

        self.update_loop()

    def is_chinese(self, text):
        """判断是否包含中文字符"""
        for char in text:
            if '\u4e00' <= char <= '\u9fa5':
                return True
        return False

    def update_loop(self):
        try:
            # 1. 截图
            img = ImageGrab.grab(bbox=SCAN_REGION)
            img_np = np.array(img)

            # 2. OCR 识别
            results = self.reader.readtext(img_np, detail=0)
            raw_text = " ".join(results).lower().replace("num.", "").strip()

            if raw_text and raw_text != self.last_text and len(raw_text) > 1:
                self.last_text = raw_text

                # 3. 自动识别语种并翻译
                if self.is_chinese(raw_text):
                    translation = self.zh_to_en.translate(raw_text)
                    mode = "中 ➔ 英"
                else:
                    translation = self.en_to_zh.translate(raw_text)
                    mode = "英 ➔ 中"

                # 4. 更新界面
                self.label.config(text=f"[{mode}]\n原文: {raw_text}\n翻译: {translation}")
                print(f"[{mode}] {raw_text} -> {translation}")
        except Exception as e:
            print(f"识别中: {e}")

        # 每 1.2 秒扫描一次
        self.root.after(1000, self.update_loop)


if __name__ == "__main__":
    app = AutoTranslator()
    app.root.mainloop()