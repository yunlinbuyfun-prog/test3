import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("簡易計算機")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        # 儲存當前的輸入表達式
        self.expression = ""
        self.input_text = tk.StringVar()

        # 建立顯示螢幕
        input_frame = self.create_display()
        input_frame.pack(side=tk.TOP)

        # 建立按鈕區域
        btns_frame = self.create_buttons()
        btns_frame.pack()

    def create_display(self):
        """建立上方顯示區域"""
        frame = tk.Frame(self.root, width=312, height=50, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
        frame.pack(side=tk.TOP)
        
        input_field = tk.Entry(frame, font=('arial', 18, 'bold'), textvariable=self.input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=10) # 增加內部高度以適應字體
        return frame

    def create_buttons(self):
        """建立按鈕佈局"""
        frame = tk.Frame(self.root, width=300, height=322.5, bg="grey")
        
        # 按鈕配置：由上而下，由左至右
        # 第一列
        self.create_btn(frame, "C", 1, 0, 3, lambda: self.btn_clear(), "#ffcccc")
        self.create_btn(frame, "/", 1, 3, 1, lambda: self.btn_click("/"))
        
        # 第二列
        self.create_btn(frame, "7", 2, 0, 1, lambda: self.btn_click(7))
        self.create_btn(frame, "8", 2, 1, 1, lambda: self.btn_click(8))
        self.create_btn(frame, "9", 2, 2, 1, lambda: self.btn_click(9))
        self.create_btn(frame, "*", 2, 3, 1, lambda: self.btn_click("*"))
        
        # 第三列
        self.create_btn(frame, "4", 3, 0, 1, lambda: self.btn_click(4))
        self.create_btn(frame, "5", 3, 1, 1, lambda: self.btn_click(5))
        self.create_btn(frame, "6", 3, 2, 1, lambda: self.btn_click(6))
        self.create_btn(frame, "-", 3, 3, 1, lambda: self.btn_click("-"))
        
        # 第四列
        self.create_btn(frame, "1", 4, 0, 1, lambda: self.btn_click(1))
        self.create_btn(frame, "2", 4, 1, 1, lambda: self.btn_click(2))
        self.create_btn(frame, "3", 4, 2, 1, lambda: self.btn_click(3))
        self.create_btn(frame, "+", 4, 3, 1, lambda: self.btn_click("+"))
        
        # 第五列
        self.create_btn(frame, "0", 5, 0, 2, lambda: self.btn_click(0))
        self.create_btn(frame, ".", 5, 2, 1, lambda: self.btn_click("."))
        self.create_btn(frame, "=", 5, 3, 1, lambda: self.btn_equal(), "#ccffcc")
        
        return frame

    def create_btn(self, frame, text, row, col, colspan, command, bg_color="white"):
        """輔助函式：快速建立按鈕"""
        tk.Button(frame, text=text, fg="black", width=10 * colspan, height=3, bd=0, bg=bg_color, cursor="hand2",
                  command=command).grid(row=row, column=col, padx=1, pady=1, columnspan=colspan, sticky="nsew")
        
        # 設定 Grid 權重讓按鈕填滿
        frame.grid_columnconfigure(col, weight=1)
        frame.grid_rowconfigure(row, weight=1)

    def btn_click(self, item):
        """處理數字與運算符號點擊"""
        self.expression = self.expression + str(item)
        self.input_text.set(self.expression)

    def btn_clear(self):
        """清除輸入"""
        self.expression = ""
        self.input_text.set("")

    def btn_equal(self):
        """計算結果"""
        try:
            # 使用 eval 函數計算字串表達式
            # 注意：在實際生產環境中，eval 需謹慎使用，但在簡易計算機中通常是可以接受的
            result = str(eval(self.expression)) 
            self.input_text.set(result)
            self.expression = result # 將結果存回，方便繼續計算
        except ZeroDivisionError:
            self.input_text.set("錯誤")
            self.expression = ""
        except SyntaxError:
            self.input_text.set("格式錯誤")
            self.expression = ""
        except Exception as e:
            self.input_text.set("錯誤")
            print(f"發生錯誤: {e}")
            self.expression = ""

if __name__ == "__main__":
    # 建立主視窗
    root = tk.Tk()
    app = CalculatorApp(root)
    # 開始主迴圈
    root.mainloop()