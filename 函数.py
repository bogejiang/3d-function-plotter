import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import re

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

class Function3DPlotter:
    def __init__(self, root):
        self.root = root
        self.root.title("3D函数图像绘制器")
        self.root.geometry("1200x700")

        # 设置样式
        self.root.configure(bg='#f0f0f0')
        self.colorbar = None  # 用于存储颜色条对象

        # 创建主框架
        self.create_input_frame()
        self.create_plot_frame()

        # 默认函数示例
        self.default_function = "x**2 + y**2"
        self.function_entry.insert(0, self.default_function)

    def create_input_frame(self):
        """创建输入控制面板"""
        input_frame = tk.Frame(self.root, bg='#f0f0f0', relief='ridge', bd=2)
        input_frame.pack(side='left', fill='y', padx=10, pady=10)

        # 标题
        title_label = tk.Label(
            input_frame,
            text="3D函数图像绘制器",
            font=("Arial", 16, "bold"),
            bg='#f0f0f0',
            fg='#333'
        )
        title_label.pack(pady=10)

        # 函数输入区域
        func_label = tk.Label(
            input_frame,
            text="输入函数 z = f(x, y):",
            font=("Arial", 12),
            bg='#f0f0f0'
        )
        func_label.pack(anchor='w', pady=(10, 5))

        self.function_entry = tk.Entry(
            input_frame,
            width=30,
            font=("Courier", 12),
            relief='sunken',
            bd=2
        )
        self.function_entry.pack(pady=5)

        # 快捷按钮区域
        quick_buttons_frame = tk.Frame(input_frame, bg='#f0f0f0')
        quick_buttons_frame.pack(pady=5)

        # 常用函数快捷按钮
        functions = [
            ("x²+y²", "x**2 + y**2"),
            ("x²-y²", "x**2 - y**2"),
            ("sin(x)cos(y)", "np.sin(x)*np.cos(y)"),
            ("exp(-(x²+y²))", "np.exp(-(x**2 + y**2))"),
            ("sqrt(x²+y²)", "np.sqrt(x**2 + y**2)")
        ]

        for text, func in functions:
            btn = tk.Button(
                quick_buttons_frame,
                text=text,
                command=lambda f=func: self.function_entry.delete(0, tk.END) or self.function_entry.insert(0, f),
                font=("Arial", 9),
                bg='#e0e0e0',
                width=12
            )
            btn.pack(side='left', padx=2, pady=2)

        # 参数设置区域
        param_frame = tk.LabelFrame(input_frame, text="参数设置", bg='#f0f0f0', font=("Arial", 10, "bold"))
        param_frame.pack(fill='x', pady=10)

        # x范围
        x_frame = tk.Frame(param_frame, bg='#f0f0f0')
        x_frame.pack(pady=5)
        tk.Label(x_frame, text="x 范围:", bg='#f0f0f0').pack(side='left')
        self.x_min = tk.Entry(x_frame, width=8)
        self.x_min.insert(0, "-5")
        self.x_min.pack(side='left', padx=2)
        tk.Label(x_frame, text="到", bg='#f0f0f0').pack(side='left')
        self.x_max = tk.Entry(x_frame, width=8)
        self.x_max.insert(0, "5")
        self.x_max.pack(side='left', padx=2)

        # y范围
        y_frame = tk.Frame(param_frame, bg='#f0f0f0')
        y_frame.pack(pady=5)
        tk.Label(y_frame, text="y 范围:", bg='#f0f0f0').pack(side='left')
        self.y_min = tk.Entry(y_frame, width=8)
        self.y_min.insert(0, "-5")
        self.y_min.pack(side='left', padx=2)
        tk.Label(y_frame, text="到", bg='#f0f0f0').pack(side='left')
        self.y_max = tk.Entry(y_frame, width=8)
        self.y_max.insert(0, "5")
        self.y_max.pack(side='left', padx=2)

        # 精度设置
        precision_frame = tk.Frame(param_frame, bg='#f0f0f0')
        precision_frame.pack(pady=5)
        tk.Label(precision_frame, text="精度:", bg='#f0f0f0').pack(side='left')
        self.precision = tk.Scale(
            precision_frame,
            from_=20,
            to=100,
            orient='horizontal',
            length=150,
            bg='#f0f0f0'
        )
        self.precision.set(50)
        self.precision.pack(side='left', padx=5)

        # 按钮区域
        button_frame = tk.Frame(input_frame, bg='#f0f0f0')
        button_frame.pack(pady=10)

        # 绘制按钮
        plot_btn = tk.Button(
            button_frame,
            text="绘制图像",
            command=self.plot_function,
            font=("Arial", 12, "bold"),
            bg='#4CAF50',
            fg='white',
            padx=20,
            pady=5
        )
        plot_btn.pack(pady=5)

        # 清除按钮
        clear_btn = tk.Button(
            button_frame,
            text="清除图像",
            command=self.clear_plot,
            font=("Arial", 10),
            bg='#f44336',
            fg='white',
            padx=20,
            pady=3
        )
        clear_btn.pack(pady=5)

        # 说明文本
        help_text = """
        使用说明:
        • 使用 x, y 作为变量
        • 支持运算: +, -, *, /, **
        • 支持函数: sin, cos, tan, exp, log, sqrt
        • 示例:
          - x**2 + y**2
          - np.sin(x)*np.cos(y)
          - np.exp(-(x**2+y**2))
        """
        help_label = tk.Label(
            input_frame,
            text=help_text,
            font=("Arial", 9),
            bg='#ffffe0',
            justify='left',
            relief='solid',
            padx=5,
            pady=5
        )
        help_label.pack(pady=10, fill='x')

    def create_plot_frame(self):
        """创建绘图框架"""
        self.plot_frame = tk.Frame(self.root, bg='white', relief='sunken', bd=2)
        self.plot_frame.pack(side='right', expand=True, fill='both', padx=10, pady=10)

        # 创建初始空图
        self.fig = Figure(figsize=(8, 6), dpi=100)
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(expand=True, fill='both')

        # 设置初始标题
        self.ax.set_title("等待输入函数...", fontsize=14)
        self.canvas.draw()

    def parse_function(self, func_str):
        """解析并处理函数字符串"""
        # 替换数学符号
        func_str = func_str.replace('²', '**2')
        func_str = func_str.replace('³', '**3')

        # 添加np.前缀到数学函数
        math_functions = ['sin', 'cos', 'tan', 'exp', 'log', 'sqrt', 'abs']
        for func in math_functions:
            func_str = func_str.replace(f'{func}(', f'np.{func}(')

        return func_str

    def plot_function(self):
        """绘制3D函数图像"""
        try:
            # 获取函数表达式
            func_str = self.function_entry.get()

            # 解析函数
            parsed_func = self.parse_function(func_str)

            # 获取参数范围
            x_min = float(self.x_min.get())
            x_max = float(self.x_max.get())
            y_min = float(self.y_min.get())
            y_max = float(self.y_max.get())

            # 检查范围有效性
            if x_min >= x_max or y_min >= y_max:
                messagebox.showerror("错误", "x或y的范围设置无效！")
                return

            # 生成网格数据
            points = self.precision.get()
            x = np.linspace(x_min, x_max, points)
            y = np.linspace(y_min, y_max, points)
            X, Y = np.meshgrid(x, y)

            # 计算z值
            # 创建安全的环境来执行函数
            safe_dict = {
                'x': X, 'y': Y, 'np': np,
                'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
                'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt,
                'abs': np.abs, 'pi': np.pi, 'e': np.e
            }

            try:
                Z = eval(parsed_func, {"__builtins__": {}}, safe_dict)
            except Exception as e:
                messagebox.showerror("函数解析错误", f"无法解析函数：{str(e)}")
                return

            # 检查Z值是否有效
            if np.isnan(Z).all() or np.isinf(Z).all():
                messagebox.showerror("错误", "函数值无效！请检查函数定义。")
                return

            # 清除之前的图像
            self.ax.clear()

            # 绘制3D曲面
            surf = self.ax.plot_surface(
                X, Y, Z,
                cmap='viridis',
                alpha=0.8,
                linewidth=0,
                antialiased=True
            )

            # 添加颜色条
            if self.colorbar is not None:  # 改成这样判断
                self.colorbar.remove()
            self.colorbar = self.fig.colorbar(surf, ax=self.ax, shrink=0.5, aspect=10)
            self.colorbar.set_label('z 值')

            # 设置标签和标题
            self.ax.set_xlabel('X 轴', fontsize=10)
            self.ax.set_ylabel('Y 轴', fontsize=10)
            self.ax.set_zlabel('Z 轴', fontsize=10)
            self.ax.set_title(f'z = {func_str}', fontsize=12)

            # 设置视角
            self.ax.view_init(elev=30, azim=45)

            # 刷新画布
            self.canvas.draw()

        except ValueError as e:
            messagebox.showerror("输入错误", f"参数值无效：{str(e)}")
        except Exception as e:
            messagebox.showerror("错误", f"绘制图像时出错：{str(e)}")

    def clear_plot(self):
        """清除图像"""
        self.ax.clear()
        self.ax.set_title("等待输入函数...", fontsize=14)
        self.ax.set_xlabel('X 轴')
        self.ax.set_ylabel('Y 轴')
        self.ax.set_zlabel('Z 轴')
        self.canvas.draw()


def main():
    """主函数"""
    root = tk.Tk()
    app = Function3DPlotter(root)
    root.mainloop()


if __name__ == "__main__":
    main()