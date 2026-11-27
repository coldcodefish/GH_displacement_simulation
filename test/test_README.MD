# GH 位移仿真
## 1. 项目简介
GH位移仿真是一款面向光电工程领域的数值计算与可视化软件。可绘制S~C、R~I₀、φᵣ~C、R~C、φᵣ~I₀、S~I₀的关系图像，并可改变内部相关的变量。

它基于光电物理模型，实现了参数计算、变量关系图像绘制及数据导出功能，支持以 Excel 格式输出计算结果，便于后续处理与分析。

软件内置完整的图形化交互界面，并已通过 Nuitka 编译为独立可执行文件（EXE），无需配置 Python 环境，双击即可运行，操作直观易用。

## 2. 功能与使用说明
### 2.1 基本使用流程
- 运行 GH位移仿真.exe，等待可视化 UI 界面加载完成。
- 在「变量选择」，选择需要分析的变量关系（如：S~C）。
- 点击「添加(+)」，新增一条计算任务函数条。
- 点击选中新增的函数条，在变量参数区修改初始默认的物理参数数值。
- 点击「图像绘制」，在绘图区生成并显示变量函数关系图像，支持点击「图像保存」保存图片。
- 选中目标函数条后，点击「数据输出」，导出所选中的函数条的计算数据至 Excel 文件。

### 2.2 全局快捷操作
- 初始化：点击界面中的「初始化」按钮，可一键重置所有界面状态，恢复至初始设置。
- 撤回：点击「撤回」按钮，可撤销上一次界面操作（不包含函数条内的参数数值修改）。

### 2.3 快捷键设置
「图像绘制」：Ctrl + Alt + N  
专为高频绘图场景设计，可快速执行绘图操作，提升使用效率。

## 3. 项目结构
```text
GH位移仿真/
├── .vscode/                   # VSCode 编辑器配置文件
├── calculate/                 # 核心计算模块
│   ├── constant.py            # 物理常数与基础参数定义
│   ├── H_3d_function.py       # 三维场计算核心函数
│   └── variables_function.py  # 变量关系与位移计算函数
├── icons/                     # 界面图标与资源文件
├── plot_img/                  # 可视化绘图模块
│   └── plot.py                # 图像绘制与保存逻辑
├── UI/                        # 图形界面模块
│   ├── API.py                 # 界面与按钮的接口
│   ├── button.py              # 按钮交互逻辑
│   └── interface.py           # 主界面布局与控件定义
├── GH位移仿真exe/              # 编译生成的可执行程序目录
├── main.py                    # 程序入口文件
└── README.MD                  # 项目说明文档（本文件）
```
## 4. 开发与运行环境
### 4.1 开发环境依赖
```bash
# 安装核心数据处理与绘图依赖
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy matplotlib pandas openpyxl

# 安装图形界面依赖（PySide6）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple PySide6
```

### 4.2 EXE 编译打包（Nuitka）
```bash
# 安装 Nuitka 编译器
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple nuitka

# 一键编译为 Windows 可执行文件
nuitka --standalone --output-name=GH位移仿真.exe --windows-icon-from-ico=icons/favicon.ico --windows-console-mode=disable --include-data-dir=icons=icons --include-data-dir=UI=UI --include-data-dir=plot_img=plot_img --include-data-dir=calculate=calculate main.py
```

## 5. 版本信息
- 项目版本：v1.0.0
- 开发语言：Python 3.10
- 图形界面：PySide6
- 打包工具：Nuitka 4.0.8

## 6. 开发运行环境
### 6.1 开发环境
本项目基于 Python 语言进行开发，采用成熟稳定的第三方库实现界面搭建、数值计算与数据可视化，具体开发配置如下：
- 操作系统：Windows 10 / Windows 11 64 位
- 开发语言：Python 3.10
- 开发工具：VS Code
- GUI 框架：PySide6（桌面可视化界面）
- 数值计算库：Numpy
- 数据处理库：Pandas、openpyxl
- 绘图可视化库：Matplotlib
- 程序编译工具：Nuitka
- 代码编码格式：UTF-8

### 6.2 开发的硬件环境(本电脑)
- 处理器：intel 13代i7-13700H
- 内存：三星 32G LPDDR5 5200MHz (4G x 8)
- 显卡：lntel(R)Iris(R)Xe Graphics (128MB/联想)
- 磁盘：Micron MTFDKBA512TFH (512GB)

### 6.3 运行环境
本软件最终通过 Nuitka 编译为独立可执行程序，用户无需安装 Python 与相关依赖库，普通电脑即可直接运行，运行配置要求如下：
- 操作系统：Windows 10 / Windows 11（64位）
- 内存要求：≥4GB
- 运行依赖：无需安装 Python、无需配置编程环境
- 运行方式：双击 GH位移仿真.exe 直接启动
- 附属要求：运行目录需保留 icons、UI、calculate、plot_img 资源文件夹，不可删除或移动

## 7. 尾声
- 说明：本次GH位移软件，是在之前计算代码的可视化UI界面的拓展软件。
- 注意事项：
1. 导出的 Excel 文件默认保存在下载文件夹，可根据需要修改保存路径。
2. 运行 EXE 时，请勿删除或移动程序目录下的 icons/等资源文件夹，否则会导致界面显示异常，或者出现报错。
3. 若需修改计算逻辑，可直接编辑 calculate/ 目录下的 Python 文件，重新运行 main.py 测试后再打包。