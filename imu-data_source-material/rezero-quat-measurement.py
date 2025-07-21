import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.spatial.transform import Rotation
import math

q_0 = Rotation.from_quat([0, 0, 0, 1])
q_a = Rotation.from_quat([0, 0, math.sqrt(2)/2, math.sqrt(2)/2])
q_b = Rotation.from_quat([0.5, 0.5, 0.5, 0.5])
q_ab = q_b.inv() * q_a

fig = plt.figure(figsize=(12,4))
fig.suptitle('Re-zero Quaternion')

orig_axes = np.eye(3)
colors = ['C0', 'C1', 'C2']
labels = ['X', 'Y', 'Z']

def plot_rotation(ax, rotation, title, reference=None, ref_alpha=0.2):
    ax.set_title(title)
    ax.view_init(azim=45)
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1, 1])
    ax.set_zlim([-1, 1])
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.set_axis_off()
    ax.set_proj_type('ortho')
    
    if reference is not None:
        ref_axes = reference.apply(orig_axes)
        for vec, color in zip(ref_axes, colors):
            ax.plot([0, vec[0]], [0, vec[1]], [0, vec[2]], 
                    color=color, alpha=ref_alpha, linewidth=2)
    
    rotated_axes = rotation.apply(orig_axes)
    for vec, color, label in zip(rotated_axes, colors, labels):
        line = ax.plot([0, vec[0]], [0, vec[1]], [0, vec[2]], 
                      color=color, linewidth=3)
        ax.text(vec[0]*1.2, vec[1]*1.2, vec[2]*1.2, label, 
               color=color, fontsize=12)
    
    ax.set_box_aspect([1, 1, 1])

ax0 = fig.add_subplot(141, projection='3d')
plot_rotation(ax0, q_0, r'$q_0$',)

ax1 = fig.add_subplot(142, projection='3d')
plot_rotation(ax1, q_a, r'$q_a$ (90° around Z)', reference=q_0)

ax2 = fig.add_subplot(143, projection='3d')
plot_rotation(ax2, q_b, r'$q_b$ (90° around Z & 90° around X)', reference=q_0)

ax4 = fig.add_subplot(144, projection='3d')
plot_rotation(ax4, q_ab, r'$q_{ab}=q_{b}^{-1}\cdot q_{a}$ (90° around X)'+'\n'+r'$q_b$ zeroed at $q_a$', reference=q_0)

plt.tight_layout()
plt.show()
fig.savefig(fname=os.path.dirname(os.path.realpath(__file__))+'/quat-demo.svg', format='svg')