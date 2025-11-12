import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from ncmdump import NeteaseCloudMusicFile

class NCMToMP3Converter:
    def __init__(self, root):
        self.root = root
        self.root.title("NCM转MP3转换器")
        self.root.geometry("600x400")
        
        # 设置样式
        style = ttk.Style()
        style.theme_use('clam')
        
        # 创建主框架
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 文件选择区域
        file_frame = ttk.LabelFrame(main_frame, text="文件操作", padding="10")
        file_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(file_frame, text="选择NCM文件", command=self.select_single_file).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(file_frame, text="选择NCM文件夹", command=self.select_folder).grid(row=0, column=1, padx=5, pady=5)
        
        # 文件列表显示
        list_frame = ttk.LabelFrame(main_frame, text="待转换文件列表", padding="5")
        list_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # 创建滚动条和列表框
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        self.file_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, height=10)
        scrollbar.config(command=self.file_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # 输出路径设置
        output_frame = ttk.LabelFrame(main_frame, text="输出设置", padding="10")
        output_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(output_frame, text="输出路径:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.output_path_var = tk.StringVar(value="C:/Users/Administrator/Desktop/Output")
        ttk.Entry(output_frame, textvariable=self.output_path_var, width=50).grid(row=0, column=1, padx=5)
        ttk.Button(output_frame, text="浏览", command=self.select_output_path).grid(row=0, column=2, padx=5)
        
        # 转换按钮
        convert_frame = ttk.Frame(main_frame)
        convert_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        self.convert_button = ttk.Button(convert_frame, text="开始转换", command=self.start_conversion)
        self.convert_button.grid(row=0, column=0, padx=10)
        
        self.batch_convert_button = ttk.Button(convert_frame, text="批量转换", command=self.start_batch_conversion)
        self.batch_convert_button.grid(row=0, column=1, padx=10)
        
        # 进度条
        progress_frame = ttk.LabelFrame(main_frame, text="转换进度", padding="10")
        progress_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.progress_var = tk.StringVar(value="准备就绪")
        ttk.Label(progress_frame, textvariable=self.progress_var).grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        self.progress_bar = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress_bar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # 配置网格权重
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # 存储文件路径
        self.ncm_files = []
        
    def select_single_file(self):
        file_paths = filedialog.askopenfilenames(
            title="选择NCM文件",
            filetypes=[("NCM files", "*.ncm"), ("All files", "*.*")]
        )
        for file_path in file_paths:
            if file_path not in self.ncm_files:
                self.ncm_files.append(file_path)
                self.file_listbox.insert(tk.END, os.path.basename(file_path))
    
    def select_folder(self):
        folder_path = filedialog.askdirectory(title="选择包含NCM文件的文件夹")
        if folder_path:
            for file_name in os.listdir(folder_path):
                if file_name.lower().endswith('.ncm'):
                    file_path = os.path.join(folder_path, file_name)
                    if file_path not in self.ncm_files:
                        self.ncm_files.append(file_path)
                        self.file_listbox.insert(tk.END, file_name)
    
    def select_output_path(self):
        output_path = filedialog.askdirectory(title="选择输出文件夹")
        if output_path:
            self.output_path_var.set(output_path)
    
    def convert_ncm_to_mp3(self, ncm_file_path, output_path):
        """转换单个NCM文件为MP3"""
        try:
            # 使用ncmdump解密NCM文件
            ncmfile = NeteaseCloudMusicFile(ncm_file_path)
            ncmfile.decrypt()
            
            # 获取文件名（不含扩展名）
            base_name = os.path.splitext(os.path.basename(ncm_file_path))[0]
            output_file_path = os.path.join(output_path, base_name + ".mp3")
            
            # 保存音频文件
            ncmfile.dump_music(output_file_path)
            
            return True, output_file_path
        except Exception as e:
            return False, str(e)
    
    def start_conversion(self):
        if not self.ncm_files:
            messagebox.showwarning("警告", "请先选择NCM文件")
            return
        
        if not os.path.exists(self.output_path_var.get()):
            os.makedirs(self.output_path_var.get())
        
        # 获取选中的文件
        selected_indices = self.file_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("警告", "请选择要转换的文件")
            return
        
        # 转换选中的文件
        for index in selected_indices:
            ncm_file = self.ncm_files[index]
            self.progress_var.set(f"正在转换: {os.path.basename(ncm_file)}")
            
            success, result = self.convert_ncm_to_mp3(ncm_file, self.output_path_var.get())
            
            if success:
                self.progress_var.set(f"转换完成: {os.path.basename(result)}")
                messagebox.showinfo("成功", f"文件转换成功: {result}")
            else:
                self.progress_var.set("转换失败")
                messagebox.showerror("错误", f"转换失败: {result}")
    
    def start_batch_conversion(self):
        if not self.ncm_files:
            messagebox.showwarning("警告", "请先选择NCM文件")
            return
        
        if not os.path.exists(self.output_path_var.get()):
            os.makedirs(self.output_path_var.get())
        
        # 在新线程中执行批量转换
        threading.Thread(target=self.batch_convert_thread, daemon=True).start()
    
    def batch_convert_thread(self):
        total_files = len(self.ncm_files)
        self.progress_bar['maximum'] = total_files
        self.progress_bar['value'] = 0
        
        for i, ncm_file in enumerate(self.ncm_files):
            self.root.after(0, lambda x=i, total=total_files: self.progress_var.set(f"正在转换 ({x+1}/{total}): {os.path.basename(ncm_file)}"))
            
            success, result = self.convert_ncm_to_mp3(ncm_file, self.output_path_var.get())
            
            if success:
                self.progress_var.set(f"转换完成: {os.path.basename(result)}")
            else:
                self.progress_var.set(f"转换失败: {os.path.basename(ncm_file)} - {result}")
            
            self.update_progress(i+1)
        
        self.root.after(0, lambda: messagebox.showinfo("完成", "所有文件转换完成"))
        self.root.after(0, lambda: self.progress_var.set("转换完成"))
    
    def update_progress(self, value):
        self.progress_bar['value'] = value

def main():
    root = tk.Tk()
    app = NCMToMP3Converter(root)
    root.mainloop()

if __name__ == "__main__":
    main()