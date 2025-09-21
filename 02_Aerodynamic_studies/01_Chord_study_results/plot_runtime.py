import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 12
})

n_chord = [10, 12, 15, 17, 20, 25]
runtime_chord = [35.0008807182312, 40.27536964416504, 47.217605113983154, 52.99462270736694, 62.90707015991211, 79.73690938949585]

plt.figure(1)
plt.scatter(n_chord, runtime_chord, label=r'Data points')

# Compute linear fit (trend line)
coeffs = np.polyfit(n_chord, runtime_chord, deg=2)
trendline = np.poly1d(coeffs)

# Generate x values for the trendline
x_trend = np.linspace(min(n_chord), max(n_chord), 100)
plt.plot(x_trend, trendline(x_trend), color='red', linestyle='--', label=r'Trend line')

plt.xlabel(r'number of elements chord')
plt.ylabel(r'Runtime ($s$)')
plt.grid(True)
plt.legend()


n_radial = [10, 12, 15, 17, 20, 22]
runtime_radial = [30.246833086013794, 38.38381600379944, 52.44700074195862, 63.43745541572571, 80.35265016555786, 93.91787958145142]
plt.figure(2)   
plt.scatter(n_radial, runtime_radial, label=r'Data points')

# Compute linear fit (trend line)
coeffs = np.polyfit(n_radial, runtime_radial, deg=2)
trendline_radial = np.poly1d(coeffs)

# Generate x values for the trendline
x_trend_radial = np.linspace(min(n_radial), max(n_radial), 100)
plt.plot(x_trend_radial, trendline_radial(x_trend_radial), color='red', linestyle='--', label=r'Trend line')

plt.xlabel(r'number of elements radial')
plt.ylabel(r'Runtime ($s$)')
plt.grid(True)
plt.legend()
plt.show()
