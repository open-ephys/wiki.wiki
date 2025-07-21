# BNO055 Data

The BNO055 is an inertial measurement unit (IMU), a device that takes various measurements regarding
its own orientation such as accelerometer, magnetometer, and gyroscope measurements. The BNO055 is
capable of fusing these data to produce absolute orientation (both quaternions and Euler angles),
acceleration, and gravity data. Open Ephys acquisition systems such as ONIX and the acquisition
board Gen3 provide an interface for acquiring this fused data from a BNO055 on an animal's headstage
or miniscope.

> [!IMPORTANT] 
> - In addition to a compatible acquisition system, the headstage itself must also be also support
>   this capability, i.e. the headstage itself must have a BNO055. 
> - The Miniscope DAQ v3 only allows acquisition of quaternion data. The other fused data is unavailable. 

## Absolute Orientation Data

Similar to how 3D position uses a reference frame comprising of three axes and an origin (if we're
using Cartesian coordinates), 3D orientation also uses a reference frame comprising of three axes
and a "zero-rotation". The BNO055's rotational reference frame axes are defined as such: 

- +X points East
- +Y points North
- +Z points opposite the direction of Earth's gravitational pull 

![enu coordinates](./imu-data_source-material/bno055_enu.svg)

This configuration is known as [East, North, Up (ENU) coordinates](https://en.wikipedia.org/wiki/Local_tangent_plane_coordinates#Local_east,_north,_up_(ENU)_coordinates).

The BNO055 also has local axes that rotate as the BNO055 rotates. The BNO055's "zero-rotation" is
defined as when its own local axes are aligned with the reference frame axes. 

### BNO055 Local Axes Mappings

The BNO055's local axes are remapped to maintain a level of consistency across headstages. For
example, the low profile 64ch SPI headstage and the Neuropixels 2.0e headstage have their local
BNO055 axes mapped as such:

<img src="./imu-data_source-material/OEPS-6571_axes.jpg" alt="low profile 64ch spi headstage (OEPS-6571) axes" width="40%"/>
<img src="./imu-data_source-material/OEPS-7745_axes.jpg" alt="neuropixels 2.0e headstage (OEPS-7745) axes" width="40%"/>

Typically +Z will align with the direction of tether. With that said, check the documentation
for your particular headstage to learn its axes mapping.

<!-- todo: link to channel maps docs -->

### Quaternions & Euler Angles

The BNO055 provides two ways of representing absolute orientation: quaternions and Euler angles. In
brief:

- Euler angles comprise of three numbers (Yaw, Pitch, and Roll) describing the rotation around three
  axes. Euler angles have the benefit of generally being more familiar to people.
- A normalized quaternion is a set of four numbers (W, X, Y, and Z) whose squares sum to one that
  can be used to represent a rotation. Most intuitively, a quaternion can represent a rotation
  (calculated from W) around a single axis (calculated from X, Y, and Z). Quaternions have the
  benefit of improved computational efficiency, easier interpolation between rotations, the
  elimination of gimbal lock, and a more consistent standard (i.e. as we'll come to see in the next
  sub-section, Euler angles can represent intrinsic or extrinsic rotations, Yaw, Roll, & Pitch
  ranges can vary, and Yaw, Roll, & Pitch rotations can be applied in varying orders).

In general, we recommend using quaternions to process absolute orientation data. The following
sub-sections are dedicated to more in-depth explanations of these orientation representations. 

#### Euler Angles

Euler angles describe a 3D rotation using three numbers, namely Yaw, Roll, and Pitch. Each number
represents a rotation around an axis. Each of these 1D rotation occurs in a distinct step to
comprise a 3D rotation. Take the following rotation as an example:

![intrinsic rotation example](./imu-data_source-material/bno055_yaw-roll-pitch-sequence_intrinsic.svg)

When the BNO055 Euler angles are calculated, the order is always as follows: Yaw first, Roll second,
and Pitch third. Note how the rotational axes changes after each subsequent step in the 3D rotation.
In particular, the Roll rotation occurs around y' instead of y in the third plot and the Pitch
rotation occurs around z'' instead of z in the fourth plot. This is known as an intrinsic rotation.

> [!NOTE] 
> The BNO055 always calculates Euler angles as an intrinsic rotation. However, it is worth
> learning about extrinsic rotations which compute Euler angles based on a fixed coordinate system.
> Let's take the same Euler angles as before as an example and assume they represent an extrinsic
> rotation instead: ![extrinsic rotation example](./imu-data_source-material/bno055_yaw-roll-pitch-sequence_extrinsic.svg)
> The end result ends up being different than from the Euler angle calculated as a intrinsic
> rotation. 

The Euler angle ranges from the BNO055 are defined as such:

- Yaw: 0° to 360° <!--(Bonsai: X, BNO055: Z)-->
- Roll: -90° to 90° <!--(Bonsai: Y, BNO055: Y)-->
- Pitch: -180° to 180° <!--(Bonsai: Z, BNO055: X)-->

The zero-rotation is obviously: Yaw=0°, Roll=0°, Pitch=0°

#### Quaternions

Quaternions are an extended complex number system (i.e. standard complex numbers introduce *i*
whereas quaternions additionally introduce *j* and *k*) with its own set rules for multiplying its
imaginary components (X*i*, Y*j*, and Z*k*). Without getting too deep into the math of quaternions,
normalized quaternions (i.e. the square of their W, X, Y, and Z components sum to 1) can be used to
represent rotations. The most intuitive way to go directly from WXYZ to visualizing a quaternion's
rotation is go to convert to an angle-axis representation in which a 3D rotation is represented by
rotation around an axis.

- $`θ = 2cos^{-1}(W)`$
- $`\hat{x} = X/sin(θ/2)`$
- $`\hat{y} = Y/sin(θ/2)`$
- $`\hat{z} = Z/sin(θ/2)`$

where  $`\hat{x}`$, $`\hat{y}`$, and $`\hat{z}`$ define an axis, and $`θ`$ defines a rotation around that axis as such:

![intrinsic rotation example](./imu-data_source-material/axis-angle.png)[^1]

In other words:

- If the imaginary components (X, Y, Z) are dominated by X, then rotation will occur in an axis
  close to the X-axis. Same for Y and Z axes.
- As the real component (W) approaches 1 or -1, rotation around that axis approaches 0°. As the real
  component approaches 0, rotation around the axis approaches 180°.

The zero-rotation then is W=1, X=0, Y=0, Z=0 or W=-1, X=0, Y=0, Z=0.

There is a lot more that can be said about quaternions, but that is outside the scope of this wiki
article. Check out [additional resources](#additional-resources) for more learning material if
you're interested. 

There are [Python examples](#python-examples) manipulating quaternions at the end of of this wiki
article if you're interested.

## Other Data

### Acceleration

Acceleration data comprises of three vectors whose magnitude are in units of $m/s^2$.
<!--according to the headstage's [BNO055 Local Axes Mappings](#bno055-local-axes-mappings). (todo: verify this)-->

### Gravity

Gravity data comprises of three vectors whose magnitude are in units of $m/s^2$.
<!-- according to the headstage's [BNO055 Local Axes Mappings](#bno055-local-axes-mappings). (todo: verify this)-->

### Temperature

Temperature is reported in units of Celsius. 

## Calibration Status

The BNO055 is constantly calibrating its gyroscope, accelerometer, and magnetometer sensors in the
background. During normal operation, it tends to gain and lose calibration. From the BNO055 Quick
Start Guide:

> The accelerometer and the gyroscope are relatively less susceptible to external disturbances,
as a result of which the offset is negligible. Moreover the accelerometer is factory
calibrated, and hence the calibration is not mandatory. For the gyroscope however leaving the
BNO055 stationary for a few seconds at any time during the operation, will facilitate full
calibration and thereby remove the zero rate offsets. Unlike the accelerometer and
gyroscope, the magnetometer calibration is mandatory immediately after every ‘power on reset’
in order for sensor fusion to create accurate results.
>
> Therefore, it is highly recommended to check the magnetometer calibration status periodically.
If the value of the two bits ‘MAG Calib Status’ is 3, then it means that the magnetometer is fully
calibrated and ready to go. If the value is 2, then the sensor fusion’s performance is still OK. If
the value is 1, then it is highly recommended to perform a Figure-8 motion to calibrate the
magnetometer. And if the value is 0, this means that the magnetometer just got disturbed by
the magnetic interference fields nearby or the environment’s magnetic fields have just
changed. And therefore the magnetometer calibration must be performed. For further details
please refer section ‘3.10 Calibration’ in the datasheet.

<!-- ## Configuring Commutator Rotation Axis

Although the commutator rotation axis does not strictly relate to understanding BNO055 data, BNO055 data is often used to
commutate a tether, so it is worth mentioning here.

For most headstage mounted in a conventional position, the default rotation axis, +Z. However, if you mount the headstage in some non-conventional way, it is possible to choose a  different axis around which to calculate tether rotations.  

todo: pending updated commutator algorithm? -->

## Python Examples

### Re-Zero Quaternion Measurements

If you wish to "re-zero" your quaternion data, i.e. calculate the rotation $`q_{ab}`$ from $`q_{a}`$
to $`q_{b}`$ instead of $`q_{0}`$ (the zero-rotation) to $`q_{b}`$, follow this example: 

``` python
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
```

The above script produces the following plots:

![quat python demo](./imu-data_source-material/quat-demo.svg)

The final plot shows $`q_{ab}=q_{b}^{-1}\cdot q_{a}`$ with the reference frame redefined from ENU
coordinates $`q_{0}`$ to $`q_{a}`$

## Additional Resources

- [BNO055 Datasheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bno055-ds000.pdf)
- [BNO055 Quick Start Guide](https://www.bosch-sensortec.com/media/boschsensortec/downloads/application_notes_1/bst-bno055-an007.pdf)
- [Quaternion & Rotations Blog by danceswithcode.net](https://danceswithcode.net/engineeringnotes/quaternions/quaternions.html)
- [Quaternion Blog by 3Blue1Brown & Ben Eater](https://eater.net/quaternions)

## Credits

[^1]: Figure from https://danceswithcode.net/engineeringnotes/quaternions/quaternions.html