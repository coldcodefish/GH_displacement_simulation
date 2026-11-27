from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QFrame, QLineEdit, QMenu
)
from PySide6.QtGui import QShortcut, QKeySequence

class interface(QMainWindow):
    variable_selected = Signal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("光电模拟")
        self.setWindowIcon(QIcon("icons/favicon.ico"))
        self.resize(1000, 618)
        self.setMinimumSize(950, 650)

        global_font = QFont(["Times New Roman", "SimSun"])
        global_font.setPointSize(14)
        self.setFont(global_font)

        self.setup_ui()

    def show_var_menu(self):
        self.var_menu.exec(self.btn_select_var.mapToGlobal(
            self.btn_select_var.rect().bottomLeft()))

    def setup_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self._create_top_bar()
        self._create_center_area()
        self._create_bottom_area()

        self.setStyleSheet("""
            QMainWindow {background-color: #fff;}
            QWidget {color: black; font-size:14px;}
            QPushButton {
                background-color:#fafafa;
                border:1px solid #666666;
                padding:8px 16px;
            }
            QPushButton:hover {background-color:#c0c0c0;}
            QLineEdit {
                background-color:#444444;
                border:1px solid #666666;
                padding:4px;
                color:black;
            }
            QMenu {
                background-color:#fff;
                color: black;
            }
            QMenu::item:selected {background-color: #555;}
            QMessageBox {background-color: #f5f5f5;}
            QMessageBox QLabel {color: #222222;}
        """)

        shortcut_draw = QShortcut(QKeySequence("Ctrl+Alt+N"), self)
        shortcut_draw.activated.connect(self.btn_img_plot.click)

    def _create_top_bar(self):
        top_h_layout = QHBoxLayout()
        top_h_layout.setContentsMargins(30,15,30,15)
        top_h_layout.setSpacing(12)

        self.btn_select_var = QPushButton("选择变量")
        self.var_menu = QMenu()
        self.var_menu.addAction("未选择变量").triggered.connect(
            lambda: self.variable_selected.emit("未选择变量"))
        self.var_menu.addAction("S~C").triggered.connect(
            lambda: self.variable_selected.emit("S~C"))
        self.var_menu.addAction("R~I₀").triggered.connect(
            lambda: self.variable_selected.emit("R~I_0"))
        self.var_menu.addAction("φᵣ~C").triggered.connect(
            lambda: self.variable_selected.emit("phi_r~C"))
        self.var_menu.addAction("R~C").triggered.connect(
            lambda: self.variable_selected.emit("R~C"))
        self.var_menu.addAction("φᵣ~I₀").triggered.connect(
            lambda: self.variable_selected.emit("phi_r~I_0"))
        self.var_menu.addAction("S~I₀").triggered.connect(
            lambda: self.variable_selected.emit("S~I_0"))
        self.btn_select_var.clicked.connect(self.show_var_menu)

        self.btn_init = QPushButton("初始化")
        self.btn_undo = QPushButton("撤回")
        self.btn_img_plot = QPushButton("图像绘制")
        self.btn_save_img = QPushButton("图像保存")
        self.btn_export_data = QPushButton("数据输出")

        top_h_layout.addWidget(self.btn_select_var)
        top_h_layout.addWidget(self.btn_init)
        top_h_layout.addWidget(self.btn_undo)
        top_h_layout.addWidget(self.btn_img_plot)
        top_h_layout.addWidget(self.btn_save_img)
        top_h_layout.addWidget(self.btn_export_data)

        top_h_layout.addStretch()

        self.var_show_label = QLabel("未选择变量")
        self.var_show_label.setStyleSheet("""
            QLabel {
                background-color: #fafafa;
                padding: 8px 20px;
                border: 1px solid #666666;
                min-width: 140px;
            }
        """)
        top_h_layout.addWidget(self.var_show_label)

        self.main_layout.addLayout(top_h_layout)

        line = QFrame()
        line.setFrameShape(QFrame.HLine) # type: ignore
        self.main_layout.addWidget(line)

    def _create_center_area(self):
        c_layout = QHBoxLayout()

        self.left_widget = QWidget()
        self.left_widget.setStyleSheet("background:#ddd")
        self.left_layout = QVBoxLayout(self.left_widget)
        self.left_layout.setContentsMargins(0,0,0,0)
        self.left_layout.setSpacing(0)

        self.btn_add = QPushButton("+")
        self.btn_add.setStyleSheet("""
            QPushButton {
                background-color:#fafafa;
                font-size:30px;
                color:black;
                border:1px solid #666666;
            }
            QPushButton:hover {
                background-color:#707070;
            }
        """)
        self.btn_add.setFixedHeight(60)
        self.left_layout.addWidget(self.btn_add)
        self.left_layout.addStretch()

        self.right_widget = QWidget()
        self.right_widget.setStyleSheet("background:#fff")

        c_layout.addWidget(self.left_widget, stretch=39)
        c_layout.addWidget(self.right_widget, stretch=61)

        self.main_layout.addLayout(c_layout, stretch=1)

        line = QFrame()
        line.setFrameShape(QFrame.HLine) # type: ignore
        self.main_layout.addWidget(line)

    def _create_bottom_area(self):
        self.bottom_widget = QWidget()
        self.bottom_widget.setStyleSheet("background:#f3f2f7")
        self.bottom_widget.setFixedHeight(250)

        self.bottom_layout = QVBoxLayout(self.bottom_widget)
        self.bottom_layout.setContentsMargins(20, 10, 20, 10)

        self.bottom_default_text = QLabel("变量显示区")
        self.bottom_default_text.setAlignment(Qt.AlignCenter) # type: ignore
        self.bottom_layout.addWidget(self.bottom_default_text)

        self.param_container = QWidget()
        self.param_layout = QVBoxLayout(self.param_container)
        self.param_layout.setSpacing(10)

        self.two_col_layout = QHBoxLayout()
        self.two_col_layout.setSpacing(40)

        self.left_col = QVBoxLayout()
        self.left_col.setSpacing(10)
        self.right_col = QVBoxLayout()
        self.right_col.setSpacing(10)

        self.row_H3d = QHBoxLayout()
        self.label_H3d = QLabel()
        self.label_H3d.setText("<b>H<sub>3d</sub></b> =")
        self.label_H3d.setAlignment(Qt.AlignRight) # type: ignore
        self.edit_H3d = QLineEdit("np.linspace(0.1, 119, 1000)")
        self.edit_H3d.setFixedWidth(300)
        self.row_H3d.addWidget(self.label_H3d)
        self.row_H3d.addWidget(self.edit_H3d)
        self.left_col.addLayout(self.row_H3d)

        self.row_kgot = QHBoxLayout()
        self.label_kgot = QLabel("K =")
        self.label_kgot.setAlignment(Qt.AlignRight) # type: ignore
        self.edit_kgot = QLineEdit("200")
        self.edit_kgot.setFixedWidth(300)
        self.row_kgot.addWidget(self.label_kgot)
        self.row_kgot.addWidget(self.edit_kgot)
        self.left_col.addLayout(self.row_kgot)

        self.row_theta = QHBoxLayout()
        self.label_theta = QLabel("θ =")
        self.label_theta.setAlignment(Qt.AlignRight) # type: ignore
        self.edit_theta = QLineEdit("57.82/180*cmath.pi")
        self.edit_theta.setFixedWidth(300)
        self.row_theta.addWidget(self.label_theta)
        self.row_theta.addWidget(self.edit_theta)
        self.right_col.addLayout(self.row_theta)

        self.row_alpha = QHBoxLayout()
        self.label_alpha = QLabel("α =")
        self.label_alpha.setAlignment(Qt.AlignRight) # type: ignore
        self.edit_alpha = QLineEdit("7.529553497477601e-07")
        self.edit_alpha.setFixedWidth(300)
        self.row_alpha.addWidget(self.label_alpha)
        self.row_alpha.addWidget(self.edit_alpha)
        self.right_col.addLayout(self.row_alpha)

        self.row_delta = QHBoxLayout()
        self.label_delta = QLabel("Δ∧ =")
        self.label_delta.setAlignment(Qt.AlignRight) # type: ignore
        self.edit_delta = QLineEdit("20")
        self.edit_delta.setFixedWidth(300)
        self.row_delta.addWidget(self.label_delta)
        self.row_delta.addWidget(self.edit_delta)
        self.left_col.addLayout(self.row_delta)

        self.row_d = QHBoxLayout()
        self.label_d = QLabel("d =")
        self.label_d.setAlignment(Qt.AlignRight) # type: ignore
        self.edit_d = QLineEdit("58e-9")
        self.edit_d.setFixedWidth(300)
        self.row_d.addWidget(self.label_d)
        self.row_d.addWidget(self.edit_d)
        self.right_col.addLayout(self.row_d)

        self.two_col_layout.addLayout(self.left_col)
        self.two_col_layout.addLayout(self.right_col)
        self.param_layout.addLayout(self.two_col_layout)

        self.param_container.hide()
        self.bottom_layout.addWidget(self.param_container)
        self.main_layout.addWidget(self.bottom_widget)