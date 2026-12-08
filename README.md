# GH Displacement Simulation

**English** | [简体中文](zh_README.MD)

## 1. Project Overview

GH Displacement Simulation is a numerical computation and visualization tool for the optoelectronic engineering field. It can plot the relationships S~C, R~I₀, φᵣ~C, R~C, φᵣ~I₀, and S~I₀, and allows the related internal variables to be modified.

Built on an optoelectronic physical model, it provides parameter calculation, plotting of variable relationships, and data export. Calculation results can be exported in Excel format for further processing and analysis.

The software includes a complete graphical user interface and has been compiled into a standalone executable (EXE) with Nuitka. No Python environment is required — just double-click to run, with an intuitive and easy-to-use workflow.

## 2. Features and Usage

### 2.1 Basic Workflow

- Run `GH位移仿真.exe` / `main.py` and wait for the visual UI to finish loading.
- Under "Variable Selection" (变量选择), choose the variable relationship to analyze (e.g., S~C).
- Click "Add (+)" (添加(+)) to create a new calculation task (function) entry.
- Click the newly added entry to select it, then adjust the default physical parameter values in the parameter area.
- Click "Plot" (图像绘制) to generate and display the relationship curve in the plotting area; "Save Image" (图像保存) is available to save the figure.
- With the target entry selected, click "Export Data" (数据输出) to export that entry's calculation data to an Excel file.

### 2.2 Global Shortcuts

- Reset: click the "Reset" (初始化) button to restore all interface states to their initial settings in one click.
- Undo: click the "Undo" (撤回) button to revert the previous interface operation (parameter value edits inside a function entry are not included).

### 2.3 Keyboard Shortcuts

"Plot" (图像绘制): Ctrl + Alt + N
Designed for high-frequency plotting scenarios, it executes the plotting action quickly and improves working efficiency.

## 3. Project Structure

```txt
GH_displacement_simulation_software/
├── calculate/                 # Core calculation module
│   ├── constant.py            # Physical constants and base parameter definitions
│   ├── H_3d_function.py       # Core functions for 3D field computation
│   └── variables_function.py  # Functions for variable relationships and displacement calculation
├── icons/                     # UI icons and resource files
├── plot_img/                  # Visualization and plotting module
│   └── plot.py                # Plotting and image-saving logic
├── UI/                        # Graphical interface module
│   ├── API.py                 # Interfaces for the UI and buttons
│   ├── button.py              # Button interaction logic
│   └── interface.py           # Main window layout and widget definitions
├── main.py                    # Program entry point
└── README.MD                  # Project documentation (this file)
```

## 4. Development and Runtime Environment

### 4.1 Development Dependencies

```bash
# Install core data-processing and plotting dependencies
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy matplotlib pandas openpyxl

# Install the GUI dependency (PySide6)
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple PySide6
```

### 4.2 Building the EXE (Nuitka)

```bash
# Install the Nuitka compiler
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple nuitka

# Build a Windows executable in one step
nuitka --standalone --output-filename=GH位移仿真.exe --windows-icon-from-ico=icons/favicon.ico --windows-console-mode=disable --include-data-dir=icons=icons --include-data-dir=UI=UI --include-data-dir=plot_img=plot_img --include-data-dir=calculate=calculate main.py
```

## 5. Version Information

- Project version: v1.0.0
- Development language: Python 3.10
- GUI: PySide6
- Build tool: Nuitka 4.0.8

## 6. Development and Runtime Environment

### 6.1 Development Environment

This project is developed in Python and uses mature, stable third-party libraries for UI construction, numerical computation, and data visualization. The development configuration is as follows:

- Operating system: Windows 10 / Windows 11 64-bit
- Development language: Python 3.10
- IDE: VS Code
- GUI framework: PySide6 (desktop visual interface)
- Numerical computation: NumPy
- Data processing: Pandas, openpyxl
- Plotting and visualization: Matplotlib
- Build tool: Nuitka
- Source encoding: UTF-8

### 6.2 Hardware Environment (This PC)

- CPU: Intel 13th Gen Core i7-13700H
- Memory: Samsung 32 GB LPDDR5 5200 MHz (4 GB × 8)
- GPU: Intel(R) Iris(R) Xe Graphics (128 MB / Lenovo)
- Storage: Micron MTFDKBA512TFH (512 GB)

### 6.3 Runtime Environment

The software is ultimately compiled by Nuitka into a standalone executable, so users do not need to install Python or any dependencies — it runs directly on an ordinary PC. The runtime requirements are as follows:

- Operating system: Windows 10 / Windows 11 (64-bit)
- Memory: ≥ 4 GB
- Runtime dependencies: no Python installation or programming environment required
- How to run: double-click `GH位移仿真.exe` to launch
- Additional requirement: the `icons`, `UI`, `calculate`, and `plot_img` resource folders must remain in the program directory and must not be deleted or moved

## 7. Closing Notes

- Note: this GH displacement software is an extension of earlier calculation code, adding a visual UI on top of it.
- Notes and caveats:
  1. Exported Excel files are saved to the Downloads folder by default; the save path can be changed as needed.
  2. When running the EXE, do not delete or move the resource folders such as `icons/` in the program directory, otherwise the UI may display incorrectly or errors may occur.
  3. To modify the calculation logic, edit the Python files under `calculate/` directly, then run `main.py` to test and rebuild the package.
