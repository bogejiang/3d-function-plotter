import tkinter as tk
from datetime import datetime
import pyautogui
import pygetwindow as gw
import time


def get_current_time():
    """获取当前时间字符串"""
    return datetime.now().strftime("%Y年%m月%d日 %H:%M:%S")


def send_to_wechat():
    """发送时间到微信聊天窗口"""
    try:
        # 1. 查找微信窗口
        wechat_windows = gw.getWindowsWithTitle('微信')

        if not wechat_windows:
            return False, "没有找到微信窗口！\n请先打开微信并选中一个聊天窗口"

        # 2. 找到最活跃的微信窗口（通常是你正在聊天的窗口）
        wechat_window = wechat_windows[0]  # 取第一个微信窗口

        # 3. 激活微信窗口（让它获得焦点）
        wechat_window.activate()
        time.sleep(0.3)  # 等待窗口激活

        # 4. 获取当前时间
        current_time = get_current_time()

        # 5. 模拟输入时间
        pyautogui.write(current_time)
        time.sleep(0.1)

        # 6. 按回车发送
        pyautogui.press('enter')

        return True, f"已成功发送：{current_time}"

    except Exception as e:
        return False, f"发送失败：{str(e)}"


def show_current_time():
    """创建主窗口"""
    # 获取当前时间
    current_time = get_current_time()

    # 创建窗口
    window = tk.Tk()
    window.title("时间助手")
    window.geometry("450x350")

    # 设置窗口居中
    window.update_idletasks()
    width = window.winfo_width()
    height = window.winfo_height()
    x = (window.winfo_screenwidth() // 2) - (width // 2)
    y = (window.winfo_screenheight() // 2) - (height // 2)
    window.geometry(f'{width}x{height}+{x}+{y}')

    # 创建主框架
    main_frame = tk.Frame(window)
    main_frame.pack(expand=True, fill='both', padx=20, pady=20)

    # 标题标签
    title_label = tk.Label(
        main_frame,
        text="时间助手",
        font=("Arial", 18, "bold"),
        fg="darkblue"
    )
    title_label.pack(pady=(0, 20))

    # 显示当前时间的标签
    time_label = tk.Label(
        main_frame,
        text=current_time,
        font=("Arial", 24, "bold"),
        fg="blue",
        bg="lightyellow",
        relief="ridge",
        padx=20,
        pady=10
    )
    time_label.pack(pady=20)

    # 创建按钮框架
    button_frame = tk.Frame(main_frame)
    button_frame.pack(pady=10)

    # 刷新时间按钮
    refresh_button = tk.Button(
        button_frame,
        text="刷新时间",
        command=lambda: refresh_time(time_label),
        font=("Arial", 10),
        width=12,
        bg="lightgray"
    )
    refresh_button.pack(side='left', padx=5)

    # 发送到微信按钮
    send_button = tk.Button(
        button_frame,
        text="发送到微信",
        command=lambda: send_to_wechat_with_status(status_label),
        font=("Arial", 10),
        width=12,
        bg="lightgreen"
    )
    send_button.pack(side='left', padx=5)

    # 状态标签（显示操作结果）
    status_label = tk.Label(
        main_frame,
        text="提示：点击'发送到微信'按钮，\n可以将当前时间发送到微信聊天窗口",
        font=("Arial", 9),
        fg="gray",
        justify='center'
    )
    status_label.pack(pady=20)

    # 使用说明
    instruction_label = tk.Label(
        main_frame,
        text="使用说明：\n1. 请先在微信中打开一个聊天窗口\n2. 点击'发送到微信'按钮\n3. 程序会自动发送当前时间",
        font=("Arial", 9),
        fg="darkgray",
        justify='left'
    )
    instruction_label.pack(pady=(10, 0))

    # 关闭按钮
    close_button = tk.Button(
        main_frame,
        text="关闭",
        command=window.destroy,
        font=("Arial", 10),
        width=10,
        bg="lightcoral"
    )
    close_button.pack(pady=15)

    # 运行窗口
    window.mainloop()


def refresh_time(time_label):
    """刷新时间显示"""
    current_time = get_current_time()
    time_label.config(text=current_time)


def send_to_wechat_with_status(status_label):
    """发送到微信并更新状态"""
    # 更新状态为"发送中..."
    status_label.config(text="正在发送...", fg="orange")
    status_label.update()  # 立即更新界面

    # 执行发送操作
    success, message = send_to_wechat()

    # 更新状态显示
    if success:
        status_label.config(text=f"✓ {message}", fg="green")
    else:
        status_label.config(text=f"✗ {message}", fg="red")

    # 3秒后恢复默认提示
    status_label.after(3000, lambda: status_label.config(
        text="提示：点击'发送到微信'按钮，\n可以将当前时间发送到微信聊天窗口",
        fg="gray"
    ))


if __name__ == "__main__":
    # 提示用户需要安装的库
    try:
        import pyautogui
        import pygetwindow
    except ImportError:
        print("请先安装必要的库：")
        print("pip install pyautogui pygetwindow")
        print("\n安装命令：")
        print("pip install pyautogui pygetwindow")
        input("按回车键退出...")
        exit()

    show_current_time()