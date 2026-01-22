import os
import sys
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import urllib.request
import urllib.error
from datetime import datetime
import json

class DownloadTask:
    def __init__(self, url, save_path, task_id):
        self.id = task_id
        self.url = url
        self.save_path = save_path
        self.filename = os.path.basename(save_path)
        self.total_size = 0
        self.downloaded_size = 0
        self.status = "等待中"
        self.speed = 0
        self.progress = 0
        self.is_paused = False
        self.is_cancelled = False
        self.thread = None
        self.current_speed = 0

class GreenDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("绿色下载器")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)
        
        self.tasks = {}
        self.tasks_lock = threading.Lock()
        self.active_count = 0
        self.max_concurrent = 3
        
        self.setup_ui()
        self.load_tasks()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
    
    def setup_ui(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(toolbar, text="新建任务", command=self.add_task).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="开始", command=self.start_selected).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="暂停", command=self.pause_selected).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="删除", command=self.delete_selected).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="清空完成", command=self.clear_completed).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="打开文件夹", command=self.open_download_folder).pack(side=tk.RIGHT, padx=5)
        
        columns = ("文件名", "大小", "进度", "速度", "状态", "URL")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", selectmode="browse")
        
        self.tree.heading("文件名", text="文件名")
        self.tree.heading("大小", text="大小")
        self.tree.heading("进度", text="进度")
        self.tree.heading("速度", text="速度")
        self.tree.heading("状态", text="状态")
        self.tree.heading("URL", text="URL")
        
        self.tree.column("文件名", width=200)
        self.tree.column("大小", width=80)
        self.tree.column("进度", width=150)
        self.tree.column("速度", width=80)
        self.tree.column("状态", width=80)
        self.tree.column("URL", width=300)
        
        scrollbar = ttk.Scrollbar(self.root, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=5)
        
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def add_task(self):
        dialog = AddTaskDialog(self.root)
        if dialog.result:
            url, save_path = dialog.result
            task_id = str(len(self.tasks) + 1)
            task = DownloadTask(url, save_path, task_id)
            self.tasks[task_id] = task
            self.add_task_to_tree(task)
            self.save_tasks()
            self.start_task(task_id)
    
    def start_selected(self):
        selected = self.tree.selection()
        for item in selected:
            task_id = self.tree.item(item)["values"][5]
            for tid, task in self.tasks.items():
                if task.url == task_id:
                    self.start_task(tid)
                    break
    
    def pause_selected(self):
        selected = self.tree.selection()
        for item in selected:
            task_id = self.tree.item(item)["values"][5]
            for tid, task in self.tasks.items():
                if task.url == task_id:
                    self.pause_task(tid)
                    break
    
    def delete_selected(self):
        selected = self.tree.selection()
        for item in selected:
            task_id = self.tree.item(item)["values"][5]
            for tid, task in self.tasks.items():
                if task.url == task_id:
                    self.delete_task(tid)
                    break
    
    def clear_completed(self):
        completed_ids = []
        for tid, task in self.tasks.items():
            if task.status == "已完成":
                completed_ids.append(tid)
        for tid in completed_ids:
            self.delete_task(tid)
    
    def open_download_folder(self):
        if self.tasks:
            first_task = next(iter(self.tasks.values()))
            folder = os.path.dirname(first_task.save_path)
            if os.path.exists(folder):
                os.startfile(folder)
    
    def add_task_to_tree(self, task):
        self.tree.insert("", tk.END, values=(
            task.filename,
            "0 MB",
            "0%",
            "0 KB/s",
            task.status,
            task.url
        ))
    
    def start_task(self, task_id):
        if self.active_count >= self.max_concurrent:
            return
        
        task = self.tasks.get(task_id)
        if not task or task.status == "下载中":
            return
        
        task.is_paused = False
        task.is_cancelled = False
        task.status = "下载中"
        self.active_count += 1
        
        task.thread = threading.Thread(target=self.download_worker, args=(task_id,))
        task.thread.daemon = True
        task.thread.start()
        
        self.update_task_display(task_id)
        self.status_var.set(f"正在下载 ({self.active_count}/{self.max_concurrent})")
    
    def pause_task(self, task_id):
        task = self.tasks.get(task_id)
        if task and task.status == "下载中":
            task.is_paused = True
            task.status = "已暂停"
            self.active_count -= 1
            self.update_task_display(task_id)
            self.save_tasks()
            self.status_var.set("就绪")
    
    def delete_task(self, task_id):
        task = self.tasks.get(task_id)
        if task:
            task.is_cancelled = True
            if task.status == "下载中":
                self.active_count -= 1
            
            for item in self.tree.get_children():
                if self.tree.item(item)["values"][5] == task.url:
                    self.tree.delete(item)
                    break
            
            del self.tasks[task_id]
            self.save_tasks()
            self.status_var.set("就绪")
    
    def download_worker(self, task_id):
        task = self.tasks.get(task_id)
        if not task:
            return
        
        try:
            request = urllib.request.Request(task.url, method="HEAD")
            request.add_header('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            with urllib.request.urlopen(request, timeout=10) as response:
                task.total_size = int(response.headers.get('Content-Length', 0))
            
            start_pos = 0
            if os.path.exists(task.save_path):
                start_pos = os.path.getsize(task.save_path)
                task.downloaded_size = start_pos
            
            if start_pos >= task.total_size:
                task.status = "已完成"
                task.progress = 100
                self.active_count -= 1
                self.update_task_display(task_id)
                self.save_tasks()
                return
            
            request = urllib.request.Request(task.url)
            request.add_header('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            if start_pos > 0:
                request.add_header('Range', f'bytes={start_pos}-')
            
            with urllib.request.urlopen(request, timeout=30) as response:
                mode = 'ab' if start_pos > 0 else 'wb'
                downloaded = start_pos
                last_time = datetime.now()
                last_downloaded = start_pos
                
                with open(task.save_path, mode) as f:
                    while not task.is_paused and not task.is_cancelled:
                        chunk = response.read(8192)
                        if not chunk:
                            break
                        
                        f.write(chunk)
                        downloaded += len(chunk)
                        task.downloaded_size = downloaded
                        
                        current_time = datetime.now()
                        time_diff = (current_time - last_time).total_seconds()
                        if time_diff >= 1:
                            speed = (downloaded - last_downloaded) / time_diff
                            task.speed = speed
                            task.current_speed = speed
                            last_time = current_time
                            last_downloaded = downloaded
                        
                        task.progress = int(downloaded * 100 / task.total_size) if task.total_size > 0 else 0
                        self.update_task_display(task_id)
            
            if not task.is_paused and not task.is_cancelled:
                task.status = "已完成"
                task.progress = 100
            
        except Exception as e:
            task.status = "错误"
            print(f"下载错误: {e}")
        
        finally:
            if task.status == "下载中":
                self.active_count -= 1
            self.save_tasks()
            self.status_var.set("就绪")
    
    def update_task_display(self, task_id):
        task = self.tasks.get(task_id)
        if not task:
            return
        
        for item in self.tree.get_children():
            if self.tree.item(item)["values"][5] == task.url:
                size_str = self.format_size(task.total_size)
                progress_str = f"{task.progress}%"
                speed_str = self.format_speed(task.speed)
                
                self.tree.item(item, values=(
                    task.filename,
                    size_str,
                    progress_str,
                    speed_str,
                    task.status,
                    task.url
                ))
                break
    
    def format_size(self, size):
        if size < 1024:
            return f"{size} B"
        elif size < 1024 * 1024:
            return f"{size / 1024:.1f} KB"
        elif size < 1024 * 1024 * 1024:
            return f"{size / 1024 / 1024:.1f} MB"
        else:
            return f"{size / 1024 / 1024 / 1024:.2f} GB"
    
    def format_speed(self, speed):
        if speed < 1024:
            return f"{speed:.0f} B/s"
        elif speed < 1024 * 1024:
            return f"{speed / 1024:.1f} KB/s"
        else:
            return f"{speed / 1024 / 1024:.1f} MB/s"
    
    def save_tasks(self):
        data = {}
        for tid, task in self.tasks.items():
            data[tid] = {
                'url': task.url,
                'save_path': task.save_path,
                'downloaded_size': task.downloaded_size,
                'total_size': task.total_size,
                'status': task.status
            }
        try:
            with open('download_tasks.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def load_tasks(self):
        if os.path.exists('download_tasks.json'):
            try:
                with open('download_tasks.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                for tid, info in data.items():
                    task = DownloadTask(info['url'], info['save_path'], tid)
                    task.downloaded_size = info.get('downloaded_size', 0)
                    task.total_size = info.get('total_size', 0)
                    task.status = info.get('status', '等待中')
                    self.tasks[tid] = task
                    self.add_task_to_tree(task)
                    
                    if task.status != "已完成":
                        task.status = "等待中"
                        self.start_task(tid)
            except:
                pass
    
    def on_close(self):
        self.save_tasks()
        self.root.destroy()

class AddTaskDialog:
    def __init__(self, parent):
        self.result = None
        self.top = tk.Toplevel(parent)
        self.top.title("新建下载任务")
        self.top.geometry("600x200")
        self.top.transient(parent)
        self.top.grab_set()
        
        ttk.Label(self.top, text="下载URL:").pack(anchor=tk.W, padx=10, pady=5)
        self.url_entry = ttk.Entry(self.top, width=70)
        self.url_entry.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(self.top, text="保存位置:").pack(anchor=tk.W, padx=10, pady=5)
        path_frame = ttk.Frame(self.top)
        path_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.path_entry = ttk.Entry(path_frame, width=50)
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        default_path = os.path.join(os.path.expanduser("~"), "Downloads")
        self.path_entry.insert(0, default_path)
        
        ttk.Button(path_frame, text="浏览...", command=self.browse_folder).pack(side=tk.LEFT, padx=5)
        
        btn_frame = ttk.Frame(self.top)
        btn_frame.pack(side=tk.BOTTOM, pady=20)
        
        ttk.Button(btn_frame, text="确定", command=self.ok).pack(side=tk.LEFT, padx=10)
        ttk.Button(btn_frame, text="取消", command=self.top.destroy).pack(side=tk.LEFT, padx=10)
        
        self.top.wait_window()
    
    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.path_entry.get())
        if folder:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, folder)
    
    def ok(self):
        url = self.url_entry.get().strip()
        path = self.path_entry.get().strip()
        
        if not url:
            messagebox.showerror("错误", "请输入下载URL")
            return
        
        if not path:
            messagebox.showerror("错误", "请选择保存位置")
            return
        
        filename = url.split('/')[-1].split('?')[0]
        if not filename:
            filename = "download"
        
        save_path = os.path.join(path, filename)
        self.result = (url, save_path)
        self.top.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = GreenDownloader(root)
    root.mainloop()
