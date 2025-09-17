import tkinter as tk
from tkinter import ttk
import tkinter.messagebox as messagebox


class WindowSizeDemo:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("窗口大小设置演示")

        # 方法1: 使用geometry方法设置初始大小
        self.root.geometry("600x400")  # 宽x高

        # 方法2: 分别设置最小和最大尺寸
        self.root.minsize(300, 200)  # 最小宽高
        self.root.maxsize(1000, 800)  # 最大宽高

        self.create_widgets()

    def create_widgets(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 标题
        title_label = ttk.Label(main_frame, text="窗口大小设置演示", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # 当前窗口大小显示
        self.size_var = tk.StringVar()
        self.update_size_display()
        size_label = ttk.Label(main_frame, textvariable=self.size_var, font=("Arial", 10))
        size_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))

        # 宽度设置
        ttk.Label(main_frame, text="宽度:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.width_var = tk.StringVar(value="600")
        width_entry = ttk.Entry(main_frame, textvariable=self.width_var, width=10)
        width_entry.grid(row=2, column=1, sticky=tk.W, pady=5)

        # 高度设置
        ttk.Label(main_frame, text="高度:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.height_var = tk.StringVar(value="400")
        height_entry = ttk.Entry(main_frame, textvariable=self.height_var, width=10)
        height_entry.grid(row=3, column=1, sticky=tk.W, pady=5)

        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)

        # 设置大小按钮
        set_size_btn = ttk.Button(button_frame, text="设置窗口大小", command=self.set_window_size)
        set_size_btn.grid(row=0, column=0, padx=5)

        # 获取当前大小按钮
        get_size_btn = ttk.Button(button_frame, text="获取当前大小", command=self.update_size_display)
        get_size_btn.grid(row=0, column=1, padx=5)

        # 居中显示按钮
        center_btn = ttk.Button(button_frame, text="窗口居中", command=self.center_window)
        center_btn.grid(row=0, column=2, padx=5)

        # 绑定窗口大小变化事件
        self.root.bind('<Configure>', self.on_window_resize)

        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

    def set_window_size(self):
        """设置窗口大小"""
        try:
            width = int(self.width_var.get())
            height = int(self.height_var.get())
            self.root.geometry(f"{width}x{height}")
        except ValueError:
            messagebox.showerror("错误", "请输入有效的数字")

    def update_size_display(self, event=None):
        """更新当前窗口大小显示"""
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        self.size_var.set(f"当前窗口大小: {width} x {height} 像素")

    def on_window_resize(self, event):
        """窗口大小改变时的事件处理"""
        if event.widget == self.root:
            self.update_size_display()

    def center_window(self):
        """使窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def run(self):
        self.root.mainloop()


# 其他GUI库的设置方法示例
def other_libraries_example():
    """其他GUI库设置窗口大小的方法"""
    examples = """
    # PyQt/PySide 设置窗口大小:
    window.resize(600, 400)
    window.setFixedSize(600, 400)  # 固定大小

    # Kivy 设置窗口大小:
    from kivy.config import Config
    Config.set('graphics', 'width', '600')
    Config.set('graphics', 'height', '400')

    # PyGame 设置窗口大小:
    screen = pygame.display.set_mode((600, 400))

    # wxPython 设置窗口大小:
    frame.SetSize((600, 400))
    frame.SetMinSize((300, 200))
    """
    return examples


if __name__ == "__main__":
    # 创建演示窗口
    app = WindowSizeDemo()
    app.run()