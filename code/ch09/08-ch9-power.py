# Extracted from chapters/9/chapter9.tex:554-574
# Label: lst:ch9-power
# Caption: Sample size and achieved power for a slope

def slope_sample_size(effect, sigma, sd_x, alpha=0.05, power=0.80):
    # How many observations to detect a slope of `effect`.
    za = st.norm.ppf(1 - alpha / 2)
    zb = st.norm.ppf(power)
    n = ((za + zb) * sigma / (effect * sd_x)) ** 2 + 2
    return int(np.ceil(n))

def achieved_power(n, effect, sigma, sd_x, alpha=0.05):
    # The more useful direction in practice: you already have n rows
    # and want to know what you could have detected. Run this BEFORE
    # reporting a null result, or you cannot distinguish 'no effect'
    # from 'no power'.
    se = sigma / (sd_x * np.sqrt(n - 2))
    za = st.norm.ppf(1 - alpha / 2)
    return float(st.norm.cdf(abs(effect) / se - za)
                 + st.norm.cdf(-abs(effect) / se - za))

print(slope_sample_size(effect=0.05, sigma=0.9, sd_x=2.1))
print(achieved_power(n=400, effect=0.05, sigma=0.9, sd_x=2.1))
