import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.transform import Rotation as R

fig = plt.figure(figsize=(16,5))

intrinsic = True
if intrinsic:
    fig.suptitle('BNO055 Euler Angle Rotation: 30° Yaw, 30° Roll, 30° Pitch')
    rotations = [
        R.from_euler('ZXY', [0, 0, 0], degrees=True),    # Initial
        R.from_euler('ZXY', [30, 0, 0], degrees=True),   # Yaw 
        R.from_euler('ZXY', [30, 30, 0], degrees=True),  # Yaw + Roll
        R.from_euler('ZXY', [30, 30, 30], degrees=True)  # Yaw + Roll + Pitch
    ]
else:
    fig.suptitle('Extrinsic Angle Rotation: 30° Yaw, 30° Roll, 30° Pitch')
    rotations = [
        R.from_euler('zxy', [0, 0, 0], degrees=True),    # Initial
        R.from_euler('zxy', [30, 0, 0], degrees=True),   # Yaw 
        R.from_euler('zxy', [30, 30, 0], degrees=True),  # Yaw + Roll
        R.from_euler('zxy', [30, 30, 30], degrees=True)  # Yaw + Roll + Pitch
    ]

titles = [
    "Initial Orientation",
    "Yaw",
    "Roll",
    "Pitch"
]

labels_rotated = [["X", "Y", "Z"],
                  ["X'", "Y'", "Z'"],
                  ["X''", "Y''", "Z''"],
                  ["X'''", "Y'''", "Z'''"]
]

labels_origin = [["", "", ""],
                 ["East", "North", "Against Gravity"],
                 ["East", "North", "Against Gravity"],
                 ["East", "North", "Against Gravity"]
]

orig_axes = np.eye(3)
colors = ['C0', 'C1', 'C2']

for i, (rot, title, label_rotated, label_origin) in enumerate(zip(rotations, titles, labels_rotated, labels_origin), 1):
    ax = fig.add_subplot(1, 4, i, projection='3d')
    ax.set_title(title)
    ax.view_init(azim=45)
    ax.set_axis_off()
    ax.set_xlim([-1, 1])
    ax.set_ylim([-1, 1])
    ax.set_zlim([-1, 1])
    line_length = 1
    label_offset = 1.2

    ax.plot([0, line_length], [0, 0], [0, 0], color='C0', alpha=0.2, linewidth=2, label="ENU X Axis")  # X 
    ax.plot([0, 0], [0, line_length], [0, 0], color='C1', alpha=0.2, linewidth=2, label="ENU Y Axis")  # Y
    ax.plot([0, 0], [0, 0], [0, line_length], color='C2', alpha=0.2, linewidth=2, label="ENU Z Axis")  # Z 
    ax.text((line_length*label_offset)+(line_length*label_offset-line_length), 0, 0, label_origin[0], color='C0', alpha=0.2,  ha='center', va='center')
    ax.text(0, (line_length*label_offset)+(line_length*label_offset-line_length), 0, label_origin[1], color='C1', alpha=0.2,  ha='center', va='center')
    ax.text(0, 0, (line_length*label_offset)+(line_length*label_offset-line_length), label_origin[2], color='C2', alpha=0.2,  ha='center', va='center')

    rotated_axes = rot.apply(orig_axes)

    for vec, color, label in zip(rotated_axes, colors, labels_rotated[0]):
        ax.plot([0, vec[0]], [0, vec[1]], [0, vec[2]], color=color, linewidth=2, label="Local BNO055 "+label)

    if intrinsic:
        for vec, color, label in zip(rotated_axes, colors, label_rotated):
            ax.text(vec[0]*label_offset, vec[1]*label_offset, vec[2]*label_offset, label, color=color, ha='center', va='center')
    else:
        for vec, color, label in zip(rotated_axes, colors, labels_rotated[0]):
            ax.text(vec[0]*label_offset, vec[1]*label_offset, vec[2]*label_offset, label, color=color, ha='center', va='center')

    ax.set_proj_type('ortho')
    ax.set_box_aspect([1, 1, 1])

handles, labels = plt.gca().get_legend_handles_labels()
fig.legend(handles, labels, loc='upper right')
plt.tight_layout()
plt.show()
if intrinsic:
    fig.savefig(fname=os.path.dirname(os.path.realpath(__file__))+'/bno055_yaw-roll-pitch-sequence_intrinsic.svg', format='svg', bbox_inches='tight')
else:
    fig.savefig(fname=os.path.dirname(os.path.realpath(__file__))+'/bno055_yaw-roll-pitch-sequence_extrinsic.svg', format='svg', bbox_inches='tight')
