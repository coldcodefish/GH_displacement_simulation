import cmath
import numpy as np
from .constant import constant

class H_3d_function:
    def fun_I_0(self, H_3d, theta, d, alpha_prime):
        epsilon_1 = constant.epsilon_1
        epsilon_0 = constant.epsilon_0
        c = constant.c
        epsilon_2 = constant.epsilon_2
        epsilon_3_l = constant.epsilon_3_l
        
        k_0 = constant.k_0

        k_1z = constant.k_1z
        k_2z = constant.k_2z

        t_12 = constant.t_12
        q = constant.q

        k = cmath.acosh(cmath.sqrt(2/alpha_prime)*q/H_3d)
        H_3 = cmath.sqrt(2/alpha_prime) *q/(cmath.cosh(k))
        epsilon_3 = epsilon_3_l + alpha_prime * abs(H_3) ** 2
        epsilon_3e = epsilon_3_l + (alpha_prime*abs(H_3d)**2)/2
        k_3z = k_0*cmath.sqrt(epsilon_3-epsilon_1*cmath.sin(theta)**2)
        t_23 = (2*(k_2z/epsilon_3))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))

        r_12 = ((k_1z/epsilon_1)-(k_2z/epsilon_2))/((k_1z/epsilon_1)+(k_2z/epsilon_2))
        r_23 = ((k_2z/epsilon_2)-(k_3z/epsilon_3e))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))
        t = (t_12*t_23*(cmath.e**(1j*k_2z*d)))/(1+r_12*r_23*cmath.e**(2*1j*k_2z*d))

        I_0 = (1/2) * cmath.sqrt(epsilon_1/(epsilon_0*c))*(abs(H_3d)**2)/(abs(t)**2)
        return I_0.real
    
    def fun_R(self, H_3d, theta, d, alpha_prime):
        epsilon_1 = constant.epsilon_1
        epsilon_2 = constant.epsilon_2
        epsilon_3_l = constant.epsilon_3_l
        k_0 = constant.k_0

        k_1z = constant.k_1z
        k_2z = constant.k_2z
        q = constant.q

        k = cmath.acosh(cmath.sqrt(2/alpha_prime)*q/H_3d)
        H_3 = cmath.sqrt(2/alpha_prime) *q/(cmath.cosh(k))
        epsilon_3 = epsilon_3_l + alpha_prime * abs(H_3) ** 2
        epsilon_3e = epsilon_3_l + (alpha_prime*abs(H_3d)**2)/2
        k_3z = k_0*cmath.sqrt(epsilon_3-epsilon_1*cmath.sin(theta)**2)

        r_12 = ((k_1z/epsilon_1)-(k_2z/epsilon_2))/((k_1z/epsilon_1)+(k_2z/epsilon_2))
        r_23 = ((k_2z/epsilon_2)-(k_3z/epsilon_3e))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))

        r = (r_12+r_23*cmath.e**(2*1j*k_2z*d))/(1+r_12*r_23*cmath.e**(2*1j*k_2z*d))
        R = abs(r)**2
        return R.real
    
    def fun_phi_r(self, H_3d, theta, d, alpha_prime):
        epsilon_1 = constant.epsilon_1
        epsilon_2 = constant.epsilon_2
        epsilon_3_l = constant.epsilon_3_l
        
        k_0 = constant.k_0

        k_1z = constant.k_1z
        k_2z = constant.k_2z

        q = constant.q
        k = cmath.acosh(cmath.sqrt(2/alpha_prime)*q/H_3d)
        H_3 = cmath.sqrt(2/alpha_prime) *q/(cmath.cosh(k))
        epsilon_3 = epsilon_3_l + alpha_prime * abs(H_3) ** 2
        epsilon_3e = epsilon_3_l + (alpha_prime*abs(H_3d)**2)/2
        k_3z = k_0*cmath.sqrt(epsilon_3-epsilon_1*cmath.sin(theta)**2)

        r_12 = ((k_1z/epsilon_1)-(k_2z/epsilon_2))/((k_1z/epsilon_1)+(k_2z/epsilon_2))
        r_23 = ((k_2z/epsilon_2)-(k_3z/epsilon_3e))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))

        r = (r_12+r_23*cmath.e**(2*1j*k_2z*d))/(1+r_12*r_23*cmath.e**(2*1j*k_2z*d))
        phi_r = np.angle(r)
        return phi_r.real

    def fun_C(self, H_3d, k_got, delta_lamb, alpha_prime, d, theta):
        epsilon_1 = constant.epsilon_1
        epsilon_0 = constant.epsilon_0
        c = constant.c
        epsilon_2 = constant.epsilon_2
        epsilon_3_l = constant.epsilon_3_l
        
        k_0 = constant.k_0
        k_2z = constant.k_2z

        t_12 = constant.t_12
        q = constant.q

        k = cmath.acosh(cmath.sqrt(2/alpha_prime)*q/H_3d)
        H_3 = cmath.sqrt(2/alpha_prime) *q/(cmath.cosh(k))
        epsilon_3 = epsilon_3_l + alpha_prime * abs(H_3) ** 2
        epsilon_3e = epsilon_3_l + (alpha_prime*abs(H_3d)**2)/2
        k_3z = k_0*cmath.sqrt(epsilon_3-epsilon_1*cmath.sin(theta)**2)
        t_23 = (2*(k_2z/epsilon_3))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))

        r_12 = constant.r_12
        r_23 = ((k_2z/epsilon_2)-(k_3z/epsilon_3e))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))
        t = (t_12*t_23*(cmath.e**(1j*k_2z*d)))/(1+r_12*r_23*cmath.e**(2*1j*k_2z*d))

        I_0 = 0.1
        temp1 = abs(H_3d)/(cmath.sqrt(2*(epsilon_1**(1/2))*epsilon_0*c*I_0)*abs(t)) - 1
        C = temp1/(delta_lamb*k_got-temp1*k_got)
        return C.real
    
    # H_3d is np.linspace
    def fun_S(self, H_3d, theta, d, alpha_prime):
        def fun_phi_r(H_3d, theta):
            epsilon_1 = constant.epsilon_1
            epsilon_2 = constant.epsilon_2
            epsilon_3_l = constant.epsilon_3_l
            
            k_0 = constant.k_0
            k_1z = constant.k_1z
            k_2z = constant.k_2z

            q = constant.q
            k = cmath.acosh(cmath.sqrt(2/alpha_prime)*q/H_3d)
            H_3 = cmath.sqrt(2/alpha_prime) *q/(cmath.cosh(k))
            epsilon_3 = epsilon_3_l + alpha_prime * abs(H_3) ** 2
            epsilon_3e = epsilon_3_l + (alpha_prime*abs(H_3d)**2)/2
            k_3z = k_0*cmath.sqrt(epsilon_3-epsilon_1*cmath.sin(theta)**2)

            r_12 = ((k_1z/epsilon_1)-(k_2z/epsilon_2))/((k_1z/epsilon_1)+(k_2z/epsilon_2))
            r_23 = ((k_2z/epsilon_2)-(k_3z/epsilon_3e))/((k_2z/epsilon_2)+(k_3z/epsilon_3e))

            r = (r_12+r_23*cmath.e**(2*1j*k_2z*d))/(1+r_12*r_23*cmath.e**(2*1j*k_2z*d))
            phi_r = np.angle(r)
            return phi_r.real
    
        epsilon_1 = constant.epsilon_1
        k_0 = constant.k_0
        delta_theta = 0.00001

        phi_r_1 = [fun_phi_r(x, theta+delta_theta) for x in H_3d]
        phi_r_1 = np.unwrap(phi_r_1)
        phi_r_2 = [fun_phi_r(x, theta-delta_theta) for x in H_3d]
        phi_r_2 = np.unwrap(phi_r_2)

        S = -(1/(cmath.sqrt(epsilon_1)*k_0))*((phi_r_1-phi_r_2)/(2*delta_theta)) *1e6
        return S.real