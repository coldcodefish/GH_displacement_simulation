import numpy as np
import cmath
from PySide6.QtWidgets import * # type: ignore
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtCore import Qt, QStandardPaths
from plot_img.plot import plot

class ButtonFunctions:
    def __init__(self, ui):
        self.ui = ui
        self.mess_flag = None
        self.now_btn = None
        self.btn_count = 1
        self.btn_dict = {}

        self.fig = Figure(figsize=(8, 4), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.ax.set_aspect('auto', adjustable='box')
        self.canvas = FigureCanvas(self.fig)

        self.ui.right_layout = QVBoxLayout(self.ui.right_widget)
        self.plot_label = QLabel("绘图区")
        self.plot_label.setAlignment(Qt.AlignCenter) # type: ignore
        self.plot_label.setStyleSheet("font-size: 30px; color: #666;")

        self.ui.right_layout.addWidget(self.plot_label)
        self.ui.right_layout.addWidget(self.canvas)
        self.canvas.hide()

    def on_variable_selected(self, text):
        if text == "未选择变量":
            self.mess_flag = None
            self.ui.btn_select_var.setStyleSheet("")
        else:
            self.mess_flag = text
            self.ui.btn_select_var.setStyleSheet("""
                QPushButton {
                    background-color: #000000;
                    color: white;
                    border: 1px solid #666666;
                    padding:8px 16px;
                }
                QPushButton:hover {
                    background-color: #555;
                }
            """)
        self.ui.var_show_label.setText(text)

    def add_function(self):
        max_bar_num = 7
        if self.btn_count - 1 >= max_bar_num:
            QMessageBox.warning(self.ui, "提示", f"最多只能创建 {max_bar_num} 个函数条！")
            return
        if not self.mess_flag:
            QMessageBox.warning(self.ui, "提示", "请先选择变量！")
            return

        btn_name = f"{self.mess_flag}-{self.btn_count}"
        new_btn = QPushButton(btn_name)
        new_btn.setCheckable(True)
        new_btn.setStyleSheet("""
            QPushButton {
                background-color:#fff;
                font-size:16px;
                color:black;
                border:1px solid #666666;
            }
            QPushButton:hover {
                background-color:#707070;
                color:white;
            }
            QPushButton:checked {
                background-color:#0078d7;
                color:white;
                border:1px solid #005a9e;
            }
        """)
        new_btn.setFixedHeight(60)
        new_btn.clicked.connect(lambda: self.on_click_item_btn(new_btn))
        self.ui.left_layout.insertWidget(self.ui.left_layout.count() - 1, new_btn)

        self.btn_dict[btn_name] = {
            "H_3d": "np.linspace(0.1, 119, 1000)",
            "k_got": "200",
            "delta_lamb": "20",
            "theta": "57.82/180*cmath.pi",
            "d": "58e-9",
            "alpha_prime": "7.529553497477601e-07",
            "var_name": self.mess_flag
        }

        self.btn_count += 1
        self.ui.btn_select_var.setEnabled(False)

    def save_current_params(self):
        if not self.now_btn:
            return
        btn_name = self.now_btn.text()
        data = self.btn_dict[btn_name]

        data["H_3d"] = self.ui.edit_H3d.text().strip()
        data["k_got"] = self.ui.edit_kgot.text().strip()
        data["delta_lamb"] = self.ui.edit_delta.text().strip()
        data["theta"] = self.ui.edit_theta.text().strip()
        data["d"] = self.ui.edit_d.text().strip()
        data["alpha_prime"] = self.ui.edit_alpha.text().strip()

    def on_click_item_btn(self, btn):
        for widget in self.ui.left_widget.findChildren(QPushButton):
            if widget != self.ui.btn_add:
                widget.setChecked(False)
        btn.setChecked(True)

        self.save_current_params()
        self.now_btn = btn
        btn_name = btn.text()
        data = self.btn_dict[btn_name]
        self.mess_flag = data["var_name"]

        self.ui.bottom_default_text.hide()
        self.ui.param_container.show()

        self.ui.edit_H3d.setText(str(data["H_3d"]))
        self.ui.edit_kgot.setText(str(data["k_got"]))
        self.ui.edit_delta.setText(str(data["delta_lamb"]))
        self.ui.edit_theta.setText(str(data["theta"]))
        self.ui.edit_d.setText(str(data["d"]))
        self.ui.edit_alpha.setText(str(data["alpha_prime"]))

        self.ui.label_H3d.show()
        self.ui.edit_H3d.show()
        self.ui.label_theta.show()
        self.ui.edit_theta.show()
        self.ui.label_d.show()
        self.ui.edit_d.show()
        self.ui.label_alpha.show()
        self.ui.edit_alpha.show()

        if "C" in self.mess_flag:
            self.ui.label_kgot.show()
            self.ui.edit_kgot.show()
            self.ui.label_delta.show()
            self.ui.edit_delta.show()
        else:
            self.ui.label_kgot.hide()
            self.ui.edit_kgot.hide()
            self.ui.label_delta.hide()
            self.ui.edit_delta.hide()

    def init_all(self):
        self.mess_flag = None
        self.now_btn = None
        self.btn_count = 1
        self.btn_dict.clear()

        self.ui.var_show_label.setText("未选择变量")
        self.ui.bottom_default_text.show()
        self.ui.param_container.hide()

        lay = self.ui.left_layout
        for i in reversed(range(lay.count())):
            item = lay.itemAt(i)
            if item and item.widget() and item.widget() != self.ui.btn_add:
                item.widget().deleteLater()

        for widget in self.ui.left_widget.findChildren(QPushButton):
            widget.setChecked(False)
        self.ui.btn_select_var.setStyleSheet("")

        self.ax.clear()
        self.canvas.draw()
        self.plot_label.show()
        self.canvas.hide()
        self.ui.btn_select_var.setEnabled(True)

    def undo(self):
        if len(self.ax.lines) > 0:
            self.ax.clear()
            self.canvas.draw()
            self.plot_label.show()
            self.canvas.hide()
            return

        if len(self.btn_dict) > 0:
            last_btn_name = list(self.btn_dict.keys())[-1]
            for i in range(self.ui.left_layout.count()):
                widget = self.ui.left_layout.itemAt(i).widget()
                if widget and widget.text() == last_btn_name:
                    widget.deleteLater()
                    break
            self.btn_dict.pop(last_btn_name)
            self.btn_count -= 1
            self.now_btn = None
            self.ui.bottom_default_text.show()
            self.ui.param_container.hide()
            return

        if self.mess_flag is not None:
            self.mess_flag = None
            self.ui.var_show_label.setText("未选择变量")
            self.ui.btn_select_var.setStyleSheet("")
            self.ui.btn_select_var.setEnabled(True)
            return

        QMessageBox.information(self.ui, "提示", "已为初始状态，无需撤回！")

    def img_plot(self):
        if not self.btn_dict:
            QMessageBox.warning(self.ui, "提示", "请先添加函数条！")
            return

        self.save_current_params()
        self.canvas.show()
        self.plot_label.hide()
        self.ax.clear()

        colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2']

        try:
            for idx, (btn_name, data) in enumerate(self.btn_dict.items()):
                H_3d = eval(data["H_3d"])
                k_got = float(data["k_got"])
                delta_lamb = float(data["delta_lamb"])
                theta = eval(data["theta"])
                d = float(data["d"])
                alpha_prime = float(data["alpha_prime"])
                mess_flag = data["var_name"]

                my_plot = plot(mess_flag)
                my_plot.fig = self.fig # type: ignore
                my_plot.ax = self.ax

                x, y = my_plot.plot_img(
                    label_mess=btn_name,
                    H_3d=H_3d,
                    k_got=k_got,
                    delta_lamb=delta_lamb,
                    theta=theta,
                    d=d,
                    alpha_prime=alpha_prime
                )

                line = self.ax.lines[-1]
                line.set_color(colors[idx % len(colors)])
                line.set_label(btn_name)

            temp = mess_flag.split('~') # type: ignore
            self.ax.set_xlabel(temp[1])
            self.ax.set_ylabel(temp[0])
            self.ax.grid(True, linestyle='--', alpha=0.7)
            self.ax.legend()
            self.ax.relim()
            self.ax.autoscale_view()
            self.ax.set_title(str(self.mess_flag), fontsize=14)
            self.canvas.draw()

        except Exception as e:
            QMessageBox.critical(self.ui, "绘图失败", f"错误信息：\n{str(e)}")

    def save_img(self):
        if not self.ax.lines:
            QMessageBox.warning(self.ui, "提示", "请先绘制图像")
            return

        try:
            download_dir = QStandardPaths.writableLocation(QStandardPaths.DownloadLocation) # type: ignore
            default_name = f"{self.mess_flag}_绘图.svg"
            file_path, _ = QFileDialog.getSaveFileName(
                self.ui, "保存图像", f"{download_dir}/{default_name}", "SVG图像 (*.svg)"
            )
            if not file_path:
                return

            my_plot = plot(list(self.btn_dict.values())[0]["var_name"])
            my_plot.fig = self.fig # type: ignore
            my_plot.ax = self.ax
            my_plot.save_img(out_path=file_path)

        except Exception as e:
            QMessageBox.critical(self.ui, "保存失败", str(e))

    def export_data(self):
        if not self.now_btn:
            QMessageBox.warning(self.ui, "提示", "请先选中一个函数条！")
            return

        try:
            self.save_current_params()
            btn_name = self.now_btn.text()
            data = self.btn_dict[btn_name]

            H_3d = eval(data["H_3d"])
            k_got = float(data["k_got"])
            delta_lamb = float(data["delta_lamb"])
            theta = eval(data["theta"])
            d = float(data["d"])
            alpha_prime = float(data["alpha_prime"])
            mess_flag = data["var_name"]

            my_plot = plot(mess_flag)
            my_plot.fig = self.fig # type: ignore
            my_plot.ax = self.ax
            x, y = my_plot.plot_img(
                label_mess=btn_name,
                H_3d=H_3d,
                k_got=k_got,
                delta_lamb=delta_lamb,
                theta=theta,
                d=d,
                alpha_prime=alpha_prime
            )

            download_dir = QStandardPaths.writableLocation(QStandardPaths.DownloadLocation) # type: ignore
            default_name = f"{mess_flag}_{btn_name}.xlsx"
            file_path, _ = QFileDialog.getSaveFileName(
                self.ui, "保存数据", f"{download_dir}/{default_name}", "Excel文件 (*.xlsx)"
            )
            if not file_path:
                return

            my_plot.save_data(x, y, out_path=file_path)

        except Exception as e:
            QMessageBox.critical(self.ui, "导出失败", f"错误：\n{str(e)}")