#! /usr/bin/python

class Rouse(object):

    def __init__(self):

        ###################
        # INPUT VARIABLES #
        ###################

        # Separate later into true input

        self.D = .3E-3
        self.rho_s = 2650
        self.rho = 1000
        self.g = 9.8
        self.C1 = 18
        self.C2 = 1
        self.nu = 1E-6

        # Depth slope for shear velocity
        self.S = 150/1200E3 # Savanna Terrace
        self.h = 4 # Maybe reasonable for floods

        # von Karman's constant
        self.kappa = 0.407

    def set_D(self, D):
        self.D = D

    def compute_ws(self):

        #####################
        # Settling velocity #
        #####################

        self.R = (self.rho_s - self.rho) / self.rho
        self.w_s = self.R*self.g*self.D**2 / \
                ( self.C1*self.nu +
                    (0.75 * self.C2 * self.R * self.g * self.D**3)**.5 )

    def compute_ustar(self):
        ##################
        # Shear velocity #
        ##################

        self.u_star = (self.g * self.h * self.S)**.5


    def compute_rouse(self):

        ################
        # Rouse number #
        ################

        self.compute_ws()
        self.compute_ustar()
        self.P = self.w_s / (self.kappa * self.u_star)


if __name__ == "__main__":
    from matplotlib import pyplot as plt
    import numpy as np

    ro = Rouse()

    D = np.logspace(-6,-2,100)
    P = []
    for _D in D:
        ro.set_D(_D)
        ro.compute_rouse()
        P.append( ro.P )

    fix, ax = plt.subplots( figsize=(11,8) )
    plt.loglog(D*1E3, P, 'k', linewidth=3)
    ax.tick_params(axis='both', which='major', labelsize=16)
    ax.tick_params(axis='both', which='minor', labelsize=16)
    plt.xlabel("Grain size [mm]", fontsize=20)
    plt.ylabel("Rouse number [--]", fontsize=20)
    plt.show()
