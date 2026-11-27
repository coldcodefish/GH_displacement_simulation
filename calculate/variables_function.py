import numpy as np
from calculate.H_3d_function import H_3d_function
from calculate.constant import constant

class variables_function:
    def __init__(self, mess_flag, label_mess='', **para):
        self.mess_flag = mess_flag
        self.label_mess = label_mess
        self.para = para

    def phi_r_C(self, ax, H_3d = np.linspace(0.1, 85, 1000),
                k_got = 200, delta_lamb=20,
                theta = constant.theta, d = constant.d, alpha_prime = constant.alpha_prime):
        fun = H_3d_function()
        
        C = [fun.fun_C(H_3d=x, k_got=k_got, delta_lamb=delta_lamb, 
                       alpha_prime = alpha_prime, d = d, theta = theta) 
                       for x in H_3d]

        phi_r = [fun.fun_phi_r(x, 
                               alpha_prime = alpha_prime, d = d, theta = theta)
                               for x in H_3d]
        phi_r = np.unwrap(phi_r)

        if self.label_mess:
            ax.plot(C, phi_r, label=self.label_mess)
            ax.legend()
        else:
            ax.plot(C, phi_r)
        
        return ax, C, phi_r
    
    def R_C(self, ax, H_3d = np.linspace(0.1, 85, 1000),
            k_got = 200, delta_lamb=20, 
            theta = constant.theta, d = constant.d, alpha_prime = constant.alpha_prime):
        fun = H_3d_function()
        
        C = [fun.fun_C(H_3d=x, k_got=k_got, delta_lamb=delta_lamb, 
                       alpha_prime = alpha_prime, d = d, theta = theta) 
                       for x in H_3d]

        R = [fun.fun_R(x, 
                       alpha_prime = alpha_prime, d = d, theta = theta) 
                       for x in H_3d]

        if self.label_mess:
            ax.plot(C, R, label=self.label_mess)
            ax.legend()
        else:
            ax.plot(C, R)
        
        return ax, C, R
    
    def S_C(self, ax, H_3d = np.linspace(0.1, 85, 1000),
            k_got = 200, delta_lamb=20, 
            theta = constant.theta, d = constant.d, alpha_prime = constant.alpha_prime):
        fun = H_3d_function()
        
        C = [fun.fun_C(H_3d=x, k_got=k_got, delta_lamb=delta_lamb, 
                       alpha_prime = alpha_prime, d = d, theta = theta) 
                       for x in H_3d]

        S = fun.fun_S(H_3d, 
                      alpha_prime = alpha_prime, d = d, theta = theta)

        if self.label_mess:
            ax.plot(C, S, label=self.label_mess)
            ax.legend()
        else:
            ax.plot(C, S)
        
        return ax, C, S
    
    def phi_r_I_0(self, ax, H_3d = np.linspace(0.1, 85, 1000), 
                  theta = constant.theta, d = constant.d, alpha_prime = constant.alpha_prime):
        fun = H_3d_function()
        
        I_0 = [fun.fun_I_0(H_3d=x, 
                           alpha_prime = alpha_prime, d = d, theta = theta) 
                           for x in H_3d]

        phi_r = [fun.fun_phi_r(x,
                               alpha_prime = alpha_prime, d = d, theta = theta) 
                               for x in H_3d]
        phi_r = np.unwrap(phi_r)

        if self.label_mess:
            ax.plot(I_0, phi_r, label=self.label_mess)
            ax.legend()
        else:
            ax.plot(I_0, phi_r)
        
        return ax, I_0, phi_r
    
    def R_I_0(self, ax, H_3d = np.linspace(0.1, 85, 1000), 
              theta = constant.theta, d = constant.d, alpha_prime = constant.alpha_prime):
        fun = H_3d_function()
        
        I_0 = [fun.fun_I_0(H_3d=x, 
                           alpha_prime = alpha_prime, d = d, theta = theta) 
                           for x in H_3d]

        R = [fun.fun_R(H_3d=x, 
                       alpha_prime = alpha_prime, d = d, theta = theta) 
                       for x in H_3d]

        if self.label_mess:
            ax.plot(I_0, R, label=self.label_mess)
            ax.legend()
        else:
            ax.plot(I_0, R)
        
        return ax, I_0, R
    
    def S_I_0(self, ax, H_3d = np.linspace(0.1, 85, 1000), 
              theta = constant.theta, d = constant.d, alpha_prime = constant.alpha_prime):
        fun = H_3d_function()
        
        I_0 = [fun.fun_I_0(H_3d=x, 
                           alpha_prime = alpha_prime, d = d, theta = theta) 
                           for x in H_3d]

        S = fun.fun_S(H_3d, 
                      alpha_prime = alpha_prime, d = d, theta = theta)

        if self.label_mess:
            ax.plot(I_0, S, label=self.label_mess)
            ax.legend()
        else:
            ax.plot(I_0, S)
        
        return ax, I_0, S