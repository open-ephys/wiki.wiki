import os
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

fig = plt.figure()
fig.suptitle('ENU Reference Frame')
ax = fig.add_subplot(projection='3d')
fig.subplots_adjust(bottom=0)
ax.set_proj_type('ortho')
ax.view_init(azim=45)
ax.set_axis_off()

line_length = 1
ax.plot([0, line_length], [0, 0], [0, 0], color='C0', linewidth=2)  # X (East)
ax.plot([0, 0], [0, line_length], [0, 0], color='C1', linewidth=2)  # Y (North)
ax.plot([0, 0], [0, 0], [0, line_length], color='C2', linewidth=2)  # Z (Against Gravity)

label_offset = 1.1
ax.text(line_length*label_offset, 0, 0, '+X\nEast', color='C0', ha='right', va='center')
ax.text(0, line_length*label_offset, 0, '+Y\nNorth', color='C1', ha='left', va='center')
ax.text(0, 0, line_length*label_offset, '+Z\nAgainst gravity', color='C2', ha='center', va='center')

ax.set_box_aspect([1, 1, 1])

plt.tight_layout()
plt.show()
fig.savefig(fname=os.path.dirname(os.path.realpath(__file__))+'/bno055_enu.svg', 
            format='svg')