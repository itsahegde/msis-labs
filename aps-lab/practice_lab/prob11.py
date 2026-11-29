from scipy.stats import norm

alpha = 0.05

z_left = norm.ppf(alpha)
print(round(z_left, 2))

z_right = norm.ppf(1 - alpha)
print(round(z_right, 2))

z = norm.ppf((1-alpha)/2)
print(round(z))