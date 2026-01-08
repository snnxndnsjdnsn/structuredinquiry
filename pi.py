import mpmath

mpmath.mp.dps = 110

def get_pi_100_digits():
    pi_val = mpmath.pi
    return str(pi_val)[:101]   # "3." + 99 digits

if __name__ == "__main__":
    print(get_pi_100_digits())
