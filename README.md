MADE BY:- SAHIL SACHIN AMBRE 

UAV Strategic Deconfliction System (Beginner Friendly)
Overview
This project focuses on building a simple and easy-to-understand strategic deconfliction system for UAVs (drones) that operate in the same airspace. Before a drone starts its mission, the system checks whether its planned path is safe by comparing it with the paths of other drones. The goal is to detect possible conflicts in advance using basic distance and time checks.
The project avoids complex flight dynamics and instead concentrates on clear logic, making it suitable for beginners.
________________________________________
Features
•	Drone paths are defined using simple waypoints
•	Each waypoint is assigned a specific time
•	Conflicts are detected by checking distance between drones
•	Time synchronization ensures fair comparison
•	Clear messages explain when and where conflicts occur
•	2D graphs help visualize drone paths and conflicts
•	Both safe and unsafe mission scenarios are demonstrated
________________________________________
Project Structure
The project is organized in a simple and modular way so that each part is easy to understand and modify. Separate files handle logic, visualization, and input data, allowing clean debugging and future expansion.
________________________________________
How to Run
1.	Ensure Python 3.9 or higher is installed on your system
2.	Install the required Python libraries
3.	Open the project folder in your terminal or command prompt
4.	Run the main Python file to start the simulation
________________________________________
Conflict Logic (Simple Explanation)
•	Each drone follows a predefined set of waypoints
•	Time is evenly distributed across all waypoints
•	Drone positions are compared at matching time intervals
•	The distance between drones is calculated
•	If the distance goes below a defined safety limit, a conflict is detected
________________________________________
AI Tool Usage
AI tools such as ChatGPT and Cursor AI were used as support during development. They helped in understanding the problem statement, creating initial code structures, and debugging errors. However, all generated code was manually reviewed, tested, and improved to ensure correctness and clarity.
________________________________________
Scalability Discussion
If this system were to be used in real-world conditions with many drones:
•	Processing would need to be distributed across multiple systems
•	Real-time drone data would be required
•	Efficient spatial search methods like quadtrees could be applied
•	Cloud-based and fault-tolerant systems would be necessary for reliability
Conclusion
This project shows a clear and practical way to handle UAV strategic deconfliction using simple logic. By checking drone positions and time steps before flight, potential collisions can be identified early and avoided safely. The system focuses on understanding the problem rather than complex mathematics, making it easy for beginners to learn and implement. With visual path representation and clear conflict messages, the results become easy to verify and trust. Overall, this project builds a strong foundation for more advanced UAV traffic management systems in the future.

