#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os
import sys

class HBuilderLauncher:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HBuilder X 版本选择器")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # 版本配置 - 快捷方式路径
        self.versions = {
            "HBuilder X (默认版本)": r"C:\Users\fjj27\Desktop\HBuilder X.lnk",
            "HBuilder X 429": r"C:\Users\fjj27\Desktop\HBuilderX 429.lnk", 
            "HBuilder X 475": r"C:\Users\fjj27\Desktop\HBuilderX 475.lnk"
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 标题
        title_label = ttk.Label(main_frame, text="选择 HBuilder X 版本", 
                               font=("Microsoft YaHei", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 版本选择区域
        version_frame = ttk.LabelFrame(main_frame, text="可用版本", padding="10")
        version_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # 版本列表
        self.version_var = tk.StringVar()
        for i, (version_name, _) in enumerate(self.versions.items()):
            radio = ttk.Radiobutton(version_frame, text=version_name, 
                                  variable=self.version_var, value=version_name)
            radio.grid(row=i, column=0, sticky=tk.W, pady=5)
        
        # 默认选择第一个版本
        self.version_var.set(list(self.versions.keys())[0])
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        # 启动按钮
        launch_btn = ttk.Button(button_frame, text="启动 HBuilder X", 
                               command=self.launch_hbuilder, style="Accent.TButton")
        launch_btn.grid(row=0, column=0, padx=(0, 10))
        
        # 刷新版本按钮
        refresh_btn = ttk.Button(button_frame, text="刷新版本列表", 
                                command=self.refresh_versions)
        refresh_btn.grid(row=0, column=1, padx=(10, 0))
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("准备就绪")
        status_label = ttk.Label(main_frame, textvariable=self.status_var, 
                                foreground="gray")
        status_label.grid(row=3, column=0, columnspan=2, pady=(20, 0))
        
        # 居中窗口
        self.center_window()
        
    def center_window(self):
        """将窗口居中显示"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def check_version_exists(self, path):
        """检查版本文件是否存在"""
        return os.path.exists(path)
        
    def launch_hbuilder(self):
        """启动选中的 HBuilder X 版本"""
        selected_version = self.version_var.get()
        if not selected_version:
            messagebox.showwarning("警告", "请选择一个版本!")
            return
            
        version_path = self.versions[selected_version]
        
        # 检查文件是否存在
        if not self.check_version_exists(version_path):
            messagebox.showerror("错误", f"版本文件不存在:\n{version_path}")
            return
            
        try:
            self.status_var.set(f"正在启动 {selected_version}...")
            self.root.update()
            
            # 启动应用程序
            if version_path.endswith('.lnk'):
                # 通过快捷方式启动
                os.startfile(version_path)
            else:
                # 直接启动exe文件
                subprocess.Popen([version_path])
                
            self.status_var.set(f"已启动 {selected_version}")
            
            # 可选：启动后自动关闭启动器
            # self.root.after(2000, self.root.destroy)
            
        except Exception as e:
            messagebox.showerror("错误", f"启动失败:\n{str(e)}")
            self.status_var.set("启动失败")
            
    def refresh_versions(self):
        """刷新版本列表，检查可用版本"""
        available_count = 0
        missing_versions = []
        
        for version_name, path in self.versions.items():
            if self.check_version_exists(path):
                available_count += 1
            else:
                missing_versions.append(version_name)
        
        if missing_versions:
            missing_text = "\n".join(missing_versions)
            messagebox.showinfo("版本检查", 
                              f"发现 {available_count} 个可用版本\n\n"
                              f"缺失的版本:\n{missing_text}")
        else:
            messagebox.showinfo("版本检查", f"所有 {available_count} 个版本都可用!")
            
        self.status_var.set(f"检查完成 - {available_count} 个版本可用")
        
    def run(self):
        """运行启动器"""
        self.root.mainloop()

if __name__ == "__main__":
    app = HBuilderLauncher()
    app.run()