
import matplotlib.pyplot as plt

def plot_paths(primary_timed, other_drones_timed, conflict_result=None):
    # Plot primary drone path
    px = [point[0] for _, point in primary_timed]
    py = [point[1] for _, point in primary_timed]
    plt.plot(px, py, 'bo-', label="Primary Drone")

    # Plot other drones
    for name, path in other_drones_timed.items():
        x = [point[0] for _, point in path]
        y = [point[1] for _, point in path]
        plt.plot(x, y, '--', label=name)

    # Mark conflict point
    if conflict_result and conflict_result["conflict"]:
        cx, cy = conflict_result["position"]
        plt.scatter(cx, cy, color='red', s=100, label="Conflict Point ❌")

    plt.xlabel("X Position")
    plt.ylabel("Y Position")
    plt.title("UAV Strategic Deconfliction Visualization")
    plt.legend()
    plt.grid(True)
    plt.show()
