from UI.interface import interface
from UI.button import ButtonFunctions

class MainWindow(interface):
    def __init__(self):
        super().__init__()
        self.func = ButtonFunctions(self)
        self.bind_all()

    def bind_all(self):
        self.variable_selected.connect(self.func.on_variable_selected)
        self.btn_init.clicked.connect(self.func.init_all)
        self.btn_undo.clicked.connect(self.func.undo)
        self.btn_img_plot.clicked.connect(self.func.img_plot)
        self.btn_save_img.clicked.connect(self.func.save_img)
        self.btn_export_data.clicked.connect(self.func.export_data)
        self.btn_add.clicked.connect(self.func.add_function)