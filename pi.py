import mpmath
mpmath.mp.dps = 110  
pi_val = mpmath.pi
print(str(pi_val)[:101])  # 1 digit before decimal + 100 after