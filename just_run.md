
我之前有个项目写的是：


### run_all.py + just_run.bat 

帮我修改这种风格:

- run_all.py：用 multiprocessing.Process 分进程启动后端和前端，延迟 3 秒等后端先起来，支持 Ctrl+C 优雅退出
- just_run.bat：激活根目录 venv，然后 python run_all.py，结束后保留窗口（cmd /k）

--- 


目录结构如下：

project-root/
  backend/        # Flask，入口 app.py，端口 5000
  frontend/       # Vite + React，npm run dev，端口 5173
  venv/           # Python 虚拟环境在根目录




### run_all.py
```python

from multiprocessing import Process
import subprocess
import os
import time

def start_api(path):
    # 启动 FastAPI 服务，使用 uvicorn。 

    # 设置工作目录为 api 子目录
    api_dir = os.path.join(path, 'backend_python_api')
    # 在 api 目录下运行 uvicorn，启动 main.py 中的 app
    subprocess.call(['uvicorn', 'main:app', '--reload', '--host', '127.0.0.1', '--port', '8000'], cwd=api_dir)

def start_frontend(path):
    # 启动 React 前端。 
    
    # 设置工作目录为 frontend_react_app 子目录
    react_dir = os.path.join(path, 'frontend_react_app')
    # 在 react_image_app 目录下运行 npm start
    subprocess.call(['npm', 'start'], cwd=react_dir, shell=(os.name == 'nt'))


if __name__ == '__main__':
   
    path = os.path.realpath(os.path.dirname(__file__))

    # 启动 API 进程
    api = Process(target=start_api, kwargs={'path': path})
    api.start()

    # 延迟 2 秒，确保 API 先启动
    time.sleep(3)

    # 启动 React 前端进程
    frontend = Process(target=start_frontend, kwargs={'path': path})
    frontend.start()

    # 等待两个进程完成，支持优雅关闭
    try:
        api.join()
        frontend.join()
    except KeyboardInterrupt:
        print("\n正在关闭...")
        api.terminate()
        frontend.terminate()
```


```bat
just_run.bat 

@echo off
setlocal EnableDelayedExpansion

echo Activating virtual environment...
call .\backend_python_api\pinterest_venv\Scripts\activate

echo Script execution completed
python run_all.py

:: Start a new command prompt with the activated virtual environment
cmd /k

```
