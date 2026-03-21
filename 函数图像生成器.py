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
        self.root.geometry("1400x800")  # 增大窗口尺寸

        # 设置样式
        self.root.configure(bg='#f0f0f0')
        self.colorbar = None  # 用于存储颜色条对象
        self.current_zoom = 1.0  # 当前缩放比例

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
            width=35,  # 增加宽度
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
            ("sin(x)cos(y)", "sin(x)*cos(y)"),
            ("exp(-(x²+y²))", "exp(-(x**2 + y**2))"),
            ("sqrt(x²+y²)", "sqrt(x**2 + y**2)")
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

        # 图像大小设置区域
        size_frame = tk.LabelFrame(input_frame, text="图像大小设置", bg='#f0f0f0', font=("Arial", 10, "bold"))
        size_frame.pack(fill='x', pady=10)

        # 图像宽度设置
        width_frame = tk.Frame(size_frame, bg='#f0f0f0')
        width_frame.pack(pady=5)
        tk.Label(width_frame, text="图像宽度:", bg='#f0f0f0').pack(side='left')
        self.width_entry = tk.Entry(width_frame, width=8)
        self.width_entry.insert(0, "10")
        self.width_entry.pack(side='left', padx=5)
        tk.Label(width_frame, text="英寸", bg='#f0f0f0').pack(side='left')

        # 图像高度设置
        height_frame = tk.Frame(size_frame, bg='#f0f0f0')
        height_frame.pack(pady=5)
        tk.Label(height_frame, text="图像高度:", bg='#f0f0f0').pack(side='left')
        self.height_entry = tk.Entry(height_frame, width=8)
        self.height_entry.insert(0, "8")
        self.height_entry.pack(side='left', padx=5)
        tk.Label(height_frame, text="英寸", bg='#f0f0f0').pack(side='left')

        # DPI设置
        dpi_frame = tk.Frame(size_frame, bg='#f0f0f0')
        dpi_frame.pack(pady=5)
        tk.Label(dpi_frame, text="DPI:", bg='#f0f0f0').pack(side='left')
        self.dpi_entry = tk.Entry(dpi_frame, width=8)
        self.dpi_entry.insert(0, "100")
        self.dpi_entry.pack(side='left', padx=5)

        # 缩放控制按钮区域
        zoom_frame = tk.LabelFrame(input_frame, text="视图控制", bg='#f0f0f0', font=("Arial", 10, "bold"))
        zoom_frame.pack(fill='x', pady=10)

        # 缩放按钮
        zoom_btn_frame = tk.Frame(zoom_frame, bg='#f0f0f0')
        zoom_btn_frame.pack(pady=5)

        zoom_in_btn = tk.Button(
            zoom_btn_frame,
            text="🔍 放大",
            command=self.zoom_in,
            font=("Arial", 10),
            bg='#2196F3',
            fg='white',
            width=10
        )
        zoom_in_btn.pack(side='left', padx=5)

        zoom_out_btn = tk.Button(
            zoom_btn_frame,
            text="🔍 缩小",
            command=self.zoom_out,
            font=("Arial", 10),
            bg='#2196F3',
            fg='white',
            width=10
        )
        zoom_out_btn.pack(side='left', padx=5)

        reset_zoom_btn = tk.Button(
            zoom_btn_frame,
            text="重置视图",
            command=self.reset_zoom,
            font=("Arial", 10),
            bg='#FF9800',
            fg='white',
            width=10
        )
        reset_zoom_btn.pack(side='left', padx=5)

        # 视角控制
        view_frame = tk.Frame(zoom_frame, bg='#f0f0f0')
        view_frame.pack(pady=5)

        tk.Label(view_frame, text="视角:", bg='#f0f0f0').pack(side='left')

        self.elev_var = tk.IntVar(value=30)
        elev_scale = tk.Scale(
            view_frame,
            from_=0,
            to=90,
            orient='horizontal',
            length=100,
            variable=self.elev_var,
            bg='#f0f0f0'
        )
        elev_scale.pack(side='left', padx=5)
        tk.Label(view_frame, text="仰角", bg='#f0f0f0').pack(side='left')

        self.azim_var = tk.IntVar(value=45)
        azim_scale = tk.Scale(
            view_frame,
            from_=0,
            to=360,
            orient='horizontal',
            length=100,
            variable=self.azim_var,
            bg='#f0f0f0'
        )
        azim_scale.pack(side='left', padx=5)
        tk.Label(view_frame, text="方位角", bg='#f0f0f0').pack(side='left')

        update_view_btn = tk.Button(
            zoom_frame,
            text="更新视角",
            command=self.update_view,
            font=("Arial", 9),
            bg='#4CAF50',
            fg='white'
        )
        update_view_btn.pack(pady=5)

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
          - sin(x)*cos(y)
          - exp(-(x**2+y**2))
        • 可调整图像大小和DPI来放大图像
        • 使用缩放按钮调整视图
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

        # 创建滚动条框架
        self.canvas_frame = tk.Frame(self.plot_frame)
        self.canvas_frame.pack(expand=True, fill='both')

        # 创建画布和滚动条
        self.canvas_container = tk.Canvas(self.canvas_frame, bg='white')
        h_scrollbar = tk.Scrollbar(self.canvas_frame, orient='horizontal', command=self.canvas_container.xview)
        v_scrollbar = tk.Scrollbar(self.canvas_frame, orient='vertical', command=self.canvas_container.yview)
        self.canvas_container.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)

        h_scrollbar.pack(side='bottom', fill='x')
        v_scrollbar.pack(side='right', fill='y')
        self.canvas_container.pack(side='left', expand=True, fill='both')

        # 创建内部框架用于放置matplotlib图形
        self.inner_frame = tk.Frame(self.canvas_container, bg='white')
        self.canvas_container.create_window((0, 0), window=self.inner_frame, anchor='nw')

        # 创建初始空图
        self.fig = Figure(figsize=(10, 8), dpi=100)  # 增大默认尺寸
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.inner_frame)
        self.canvas.get_tk_widget().pack(expand=True, fill='both')

        # 绑定配置事件
        self.inner_frame.bind('<Configure>', self.on_frame_configure)

        # 设置初始标题
        self.ax.set_title("等待输入函数...", fontsize=14)
        self.canvas.draw()

    def on_frame_configure(self, event):
        """当框架大小改变时更新滚动区域"""
        self.canvas_container.configure(scrollregion=self.canvas_container.bbox('all'))

    def resize_figure(self):
        """调整图像大小"""
        try:
            width = float(self.width_entry.get())
            height = float(self.height_entry.get())
            dpi = int(self.dpi_entry.get())

            self.fig.set_size_inches(width, height)
            self.fig.set_dpi(dpi)
            self.canvas.draw()
        except:
            pass

    def zoom_in(self):
        """放大视图"""
        self.current_zoom *= 1.2
        self.update_zoom()

    def zoom_out(self):
        """缩小视图"""
        self.current_zoom /= 1.2
        self.update_zoom()

    def reset_zoom(self):
        """重置缩放"""
        self.current_zoom = 1.0
        self.update_zoom()

    def update_zoom(self):
        """更新缩放"""
        # 调整图像大小
        try:
            base_width = float(self.width_entry.get())
            base_height = float(self.height_entry.get())

            new_width = base_width * self.current_zoom
            new_height = base_height * self.current_zoom

            self.fig.set_size_inches(new_width, new_height)
            self.fig.tight_layout()
            self.canvas.draw()
        except:
            pass

    def update_view(self):
        """更新视角"""
        try:
            elev = self.elev_var.get()
            azim = self.azim_var.get()
            self.ax.view_init(elev=elev, azim=azim)
            self.canvas.draw()
        except:
            pass

    def parse_function(self, func_str):
        """解析并处理函数字符串，自动添加np.前缀"""
        # 替换数学符号
        func_str = func_str.replace('²', '**2')
        func_str = func_str.replace('³', '**3')

        # 使用正则表达式智能添加np.前缀
        math_functions = ['sin', 'cos', 'tan', 'exp', 'log', 'sqrt', 'abs']

        for func in math_functions:
            pattern = r'(?<![a-zA-Z0-9_\.])' + func + r'\('
            func_str = re.sub(pattern, f'np.{func}(', func_str)

        return func_str

    def plot_function(self):
        """绘制3D函数图像"""
        try:
            # 调整图像大小
            self.resize_figure()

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

            # 清除之前的颜色条
            if self.colorbar is not None:
                try:
                    self.colorbar.remove()
                    self.colorbar = None
                except:
                    pass

            # 绘制3D曲面
            surf = self.ax.plot_surface(
                X, Y, Z,
                cmap='viridis',
                alpha=0.8,
                linewidth=0,
                antialiased=True
            )

            # 添加颜色条
            self.colorbar = self.fig.colorbar(surf, ax=self.ax, shrink=0.5, aspect=10)
            self.colorbar.set_label('z 值')

            # 设置标签和标题
            self.ax.set_xlabel('X 轴', fontsize=10)
            self.ax.set_ylabel('Y 轴', fontsize=10)
            self.ax.set_zlabel('Z 轴', fontsize=10)
            self.ax.set_title(f'z = {func_str}', fontsize=12)

            # 设置视角
            elev = self.elev_var.get()
            azim = self.azim_var.get()
            self.ax.view_init(elev=elev, azim=azim)

            # 调整布局
            self.fig.tight_layout()

            # 刷新画布
            self.canvas.draw()

        except ValueError as e:
            messagebox.showerror("输入错误", f"参数值无效：{str(e)}")
        except Exception as e:
            messagebox.showerror("错误", f"绘制图像时出错：{str(e)}")

    def clear_plot(self):
        """清除图像"""
        # 清除颜色条
        if self.colorbar is not None:
            try:
                self.colorbar.remove()
                self.colorbar = None
            except:
                pass

        # 清除图像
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