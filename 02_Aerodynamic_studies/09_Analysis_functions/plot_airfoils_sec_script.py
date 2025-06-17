import numpy as np
import matplotlib.pyplot as plt

from optimization_propeller_blade import mesh_functions as mfun

radial_section_pos = [0, 0.5, 1]
thickness_weights = [[0.52800148, 0.53254502, 0.09105901], [0.51649643, 0.77523316, 0.05343015], [0.85244754, 0.84668791, 0.18442874]]
camber_weights =  [[0.06616337, 0.00984301, 0.10060965], [0.00614184, 0.59237399, 0.42226893], [0.39632797, 0.31016978, 0.49270947]]

number_chords_generate = 100

# chord_normalized_pos = np.linspace(0, 1, number_chords_generate+1)

lower_surf = np.ones((number_chords_generate, len(radial_section_pos)))
upper_surf = np.ones((number_chords_generate +1,len(radial_section_pos)))

for section in range(len(radial_section_pos)):
    camber_line, thickness, chord_pos_normalized = mfun.cst_thick_camber(thickness_weights[section], camber_weights[section], number_chords_generate+1)
    lower_surf[:,section] = camber_line[1:] - thickness[1:]/2
    upper_surf[:,section] = camber_line + thickness/2

    plt.figure(section)
    plt.plot(chord_pos_normalized[1:], lower_surf[:,section], "b")
    plt.plot(chord_pos_normalized, upper_surf[:,section], "b")
    plt.axis("equal")
plt.show()
    