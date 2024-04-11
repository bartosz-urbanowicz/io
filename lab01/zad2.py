import random
import math
import scipy.constants
import matplotlib.pyplot as plt

def plot_trajectory(angle_deg):
    angle_rad = math.radians(angle_deg)
    v_x = v * math.cos(angle_rad)
    v_y = v * math.sin(angle_rad)
    t_flight = (v_y + math.sqrt(v_y**2 + 2 * g * h)) / g

    # Time intervals
    dt = 0.01
    t = 0
    x_values = []
    y_values = []

    while t <= t_flight:
        x = v_x * t
        y = h + v_y * t - 0.5 * g * t**2
        x_values.append(x)
        y_values.append(y)
        t += dt

    plt.plot(x_values, y_values)
    plt.xlabel('Distance (m)')
    plt.ylabel('Height (m)')
    plt.title('Projectile Trajectory')
    plt.grid(True)
    plt.savefig('trajektoria.png')
    plt.show()

h = 100
v = 50
g = 9.81
targetDistance = random.randint(50, 340)
margin = 5
print("odległość od celu: ", targetDistance, "m")
angle_deg = int(input("podaj kąt: "))
angle_rad = math.radians(angle_deg)

hitDistance = ((v * math.sin(angle_rad)) + math.sqrt((pow(v, 2) * pow(math.sin(angle_rad), 2)) + (2 * g * h))) * ((v * math.cos(angle_rad)) / g)

print("pocisk przeleciał", hitDistance, "m")
if (abs(targetDistance - hitDistance) > margin):
    print("przegrałeś")
else:
    print("wygrałeś")

plot_trajectory(angle_deg)