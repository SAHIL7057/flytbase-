from PLOT import plot_paths

#waypoints
primary_drone = [
    (0, 0),
    (5, 5),
    (10, 10)
]

# Other drones in the airspace
other_drones = {
    "Drone2": [(0, 10), (5, 10), (10, 10)],
    "Drone3": [(10, 0), (10, 5), (10, 10)]
}

# Mission time window (seconds)
start_time = 0
end_time = 10

print("Drone paths and time window loaded successfully")

from LOGIC import calculate_distance

print("Test distance:", calculate_distance((0,0), (3,4)))

from LOGIC import assign_time_to_waypoints

primary_timed = assign_time_to_waypoints(primary_drone, start_time, end_time)

print("Primary drone timed waypoints:")
for t, point in primary_timed:
    print(f"Time {t} sec -> Position {point}")

from LOGIC import assign_time_to_waypoints, check_for_conflict

# time to primary drone
primary_timed = assign_time_to_waypoints(primary_drone, start_time, end_time)

# time to other drones
other_drones_timed = {}
for name, path in other_drones.items():
    other_drones_timed[name] = assign_time_to_waypoints(path, start_time, end_time)

# conflict
result = check_for_conflict(primary_timed, other_drones_timed)

if result["conflict"]:
    print("Conflict detected!")
    print("Drone:", result["drone"])
    print("Time:", result["time"])
    print("Position:", result["position"])
    print("Distance:", result["distance"])
else:
    print(" Mission is clear")

# Show visualization
plot_paths(primary_timed, other_drones_timed, result)
