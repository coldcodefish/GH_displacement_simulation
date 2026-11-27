import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import pandas as pd

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from calculate.variables_function import variables_function

# 字体设置
font = {'family': 'Times New Roman'}
plt.rc('font', **font)

class plot:
    def __init__(self, mess_flag):
        self.mess_flag = mess_flag
        self.fig = None
        self.ax = None

    def plot_img(self, label_mess='', **para):
        fun = variables_function(self.mess_flag, label_mess, para=para)

        if self.mess_flag == 'phi_r~C':
            self.ax, x, y = fun.phi_r_C(self.ax, para['H_3d'], para['k_got'],
                para['delta_lamb'], alpha_prime=para['alpha_prime'], d=para['d'],
                theta=para['theta']
            )

        elif self.mess_flag == 'R~C':
            self.ax, x, y = fun.R_C(self.ax, para['H_3d'], para['k_got'],
                para['delta_lamb'],  alpha_prime=para['alpha_prime'], d=para['d'],
                theta=para['theta']
            )

        elif self.mess_flag == 'S~C':
            self.ax, x, y = fun.S_C(self.ax, para['H_3d'], para['k_got'],
                para['delta_lamb'], alpha_prime=para['alpha_prime'], d=para['d'],
                theta=para['theta']
            )

        elif self.mess_flag == 'phi_r~I_0':
            self.ax, x, y = fun.phi_r_I_0(self.ax, para['H_3d'],
                alpha_prime=para['alpha_prime'], d=para['d'],
                theta=para['theta']
            )

        elif self.mess_flag == 'R~I_0':
            self.ax, x, y = fun.R_I_0(self.ax, para['H_3d'],
                alpha_prime=para['alpha_prime'], d=para['d'],
                theta=para['theta']
            )

        elif self.mess_flag == 'S~I_0':
            self.ax, x, y = fun.S_I_0(self.ax, para['H_3d'],
                alpha_prime=para['alpha_prime'], d=para['d'],
                theta=para['theta']
            )

        else:
            print("an unknown variable appeared.")
            return [], []

        # 样式
        temp = self.mess_flag.split('~')
        self.ax.set_xlabel(temp[1])
        self.ax.set_ylabel(temp[0])
        self.ax.grid(True, linestyle='--', alpha=0.7)
        
        return x, y

    def save_img(self, label_mess='', out_path=None):
        if not out_path:
            if label_mess:
                out_path = r"./result/out_img/"+ self.mess_flag + "_" + label_mess + '.svg'
            else:
                out_path = r"./result/out_img/"+ self.mess_flag + ".svg"

        self.fig.savefig(out_path, format='svg', dpi=600, bbox_inches='tight') # type: ignore
        print(f"Save the image to: {out_path}.")

    def save_data(self, x, y, label_mess='', out_path=None):
        if not out_path:
            if label_mess:
                out_path = r"./result/out_data/"+ self.mess_flag + "_" + label_mess + '.xlsx'
            else:
                out_path = r"./result/out_data/"+ self.mess_flag + ".xlsx"

        temp = self.mess_flag.split('~')
        df = pd.DataFrame({temp[1]: x, temp[0]: y})
        df.to_excel(out_path, index=False)
        print(f"Save the data to: {out_path}.")