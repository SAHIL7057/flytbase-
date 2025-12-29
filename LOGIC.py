
import math
def calculate_distance(point1, point2):
    """
    Calculates distance between two points (x, y)
    """
    x1, y1 = point1
    x2, y2 = point2

    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance
def assign_time_to_waypoints(waypoints, start_time, end_time):
    """
    Assigns time to each waypoint equally
    Returns list of (time, (x, y))
    """
    total_points = len(waypoints)
    time_step = (end_time - start_time) / (total_points - 1)

    timed_waypoints = []

    for i in range(total_points):
        time = start_time + i * time_step
        timed_waypoints.append((time, waypoints[i]))

    return timed_waypoints

def check_for_conflict(primary_timed, other_drones_timed, safety_distance=1.5):
    """
    Checks if any drone conflicts with primary drone
    Returns conflict details if found
    """
    for p_time, p_point in primary_timed:
        for drone_name, drone_path in other_drones_timed.items():
            for o_time, o_point in drone_path:
                
                # Check if time matches (small tolerance)
                if abs(p_time - o_time) < 0.01:
                    
                    # Check distance
                    dist = calculate_distance(p_point, o_point)
                    
                    if dist < safety_distance:
                        return {
                            "conflict": True,
                            "drone": drone_name,
                            "time": p_time,
                            "position": p_point,
                            "distance": dist
                        }

    return {"conflict": False}
