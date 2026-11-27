import cmath

class constant:
    epsilon_1 = 3.6; epsilon_0 = 8.854e-12; c = 3e8
    epsilon_2 = -57.8+0.6j; theta = 57.82/180*cmath.pi
    lamb = 1.06e-6 #lamb replace lambda
    d = 58e-9; epsilon_3_l = 2.46; n_2 = 2e-9
    
    alpha_prime = n_2/(epsilon_0*c)
    k_0 = 2*cmath.pi/lamb

    k_1z = k_0 * cmath.sqrt(epsilon_1)*cmath.cos(theta)
    k_2z = k_0 * cmath.sqrt(epsilon_2-epsilon_1*cmath.sin(theta)**2)

    t_12 = (2*(k_1z/epsilon_1))/((k_1z/epsilon_1)+(k_2z/epsilon_2))
    q = cmath.sqrt(epsilon_1*cmath.sin(theta)**2-epsilon_3_l)

    r_12 = ((k_1z/epsilon_1)-(k_2z/epsilon_2))/((k_1z/epsilon_1)+(k_2z/epsilon_2))