import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

fig = plt.figure()
fig.suptitle('BNO055 Yaw, Roll, and Pitch')
ax = fig.add_subplot(projection='3d')
fig.subplots_adjust(bottom=0)
ax.set_proj_type('ortho')
ax.view_init(azim=45)
ax.set_axis_off()

line_length = 1
ax.plot([0, line_length], [0, 0], [0, 0], color='C0', linewidth=2)  # X (Roll)
ax.plot([0, 0], [0, line_length], [0, 0], color='C1', linewidth=2)  # Y (Pitch)
ax.plot([0, 0], [0, 0], [0, line_length], color='C2', linewidth=2)  # Z (Yaw)

label_offset = 1.1
ax.text(line_length*label_offset, 0, 0, '+X (Roll)\n-90° to 90°', color='C0', ha='right', va='center')
ax.text(0, line_length*label_offset, 0, '+Y (Pitch)\n-180° to 180°', color='C1', ha='left', va='center')
ax.text(0, 0, line_length*label_offset, '+Z (Yaw)\n0° to 360°', color='C2', ha='center', va='center')

# def create_3d_sector(radius, normal, theta_range, color, surface_alpha=0.1, line_alpha=0.2):

#     theta1, theta2 = theta_range
#     theta = np.linspace(np.radians(theta1), np.radians(theta2), 30)
    
#     x = radius * np.cos(theta)
#     y = radius * np.sin(theta)
    
#     if normal == 'x':
#         vertices = np.vstack([np.zeros_like(x), x, y]).T
#     elif normal == 'y':
#         vertices = np.vstack([x, np.zeros_like(x), y]).T
#     elif normal == 'z': 
#         vertices = np.vstack([x, y, np.zeros_like(x)]).T
    
#     vertices = np.vstack([vertices, [0, 0, 0]])
    
#     poly = Poly3DCollection([vertices], alpha=surface_alpha, color=color)
#     ax.add_collection3d(poly)
    
#     outline = np.vstack([vertices[:-1], vertices[0]])
#     ax.plot(outline[:,0], outline[:,1], outline[:,2], color=color, alpha=line_alpha)


# create_3d_sector(0.6, 'x', (-90, 90), 'C0')  # Roll
# create_3d_sector(0.4, 'y', (-180, 180), 'C1')  # Pitch
# create_3d_sector(0.5, 'z', (0, 360), 'C2')  # Yaw

ax.set_box_aspect([1, 1, 1])

plt.tight_layout()
plt.show()
fig.savefig(fname=os.path.dirname(os.path.realpath(__file__))+'/bno055_yaw-roll-pitch.svg', 
            format='svg')