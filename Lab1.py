class ReflexAgent:
    def __init__(self, grid, max_steps=50):
        self.grid = grid
        self.position = self.find_start()
        self.tasks = self.find_tasks()
        self.visited_positions = set()  # Track visited positions to avoid revisiting
        self.max_steps = max_steps  # Max number of steps to avoid infinite loops
        self.steps_taken = 0  # To count steps taken by the agent
    
    def find_start(self):
        # Find the starting position 'A'
        for r in range(len(self.grid)):
            for c in range(len(self.grid[r])):
                if self.grid[r][c] == 'A':
                    return (r, c)
        return None

    def find_tasks(self):
        # Find all positions where task 'T' is located
        tasks = set()
        for r in range(len(self.grid)):
            for c in range(len(self.grid[r])):
                if self.grid[r][c] == 'T':
                    tasks.add((r, c))
        return tasks

    def is_valid_move(self, position):
        r, c = position
        return 0 <= r < len(self.grid) and 0 <= c < len(self.grid[0]) and self.grid[r][c] != '#'

    def get_neighbors(self, position):
        r, c = position
        # Possible movements: up, down, left, right
        neighbors = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
        # Only return valid neighbors (not walls or out of bounds)
        return [neighbor for neighbor in neighbors if self.is_valid_move(neighbor)]

    def move_towards(self, target):
        r, c = self.position
        target_r, target_c = target
        # Get all valid neighbors
        valid_neighbors = self.get_neighbors(self.position)

        # If the target is a valid neighbor, move there directly
        if target in valid_neighbors:
            return target
        
        # If not, return the closest valid neighbor (based on Manhattan distance)
        closest = None
        min_distance = float('inf')

        for neighbor in valid_neighbors:
            distance = abs(neighbor[0] - target_r) + abs(neighbor[1] - target_c)
            if distance < min_distance and neighbor not in self.visited_positions:
                min_distance = distance
                closest = neighbor

        # If no valid neighbor can move, return the current position (stuck)
        if closest is None:
            return self.position

        return closest

    def print_grid(self):
        # Print the grid with the agent's current position
        grid_copy = [row[:] for row in self.grid]
        r, c = self.position
        grid_copy[r][c] = 'A'  # Mark the agent's position with 'A'
        
        for row in grid_copy:
            print(" ".join(row))
        print()  # Empty line for better readability

    def step(self):
        # Reflex agent logic: prioritize task collection and exit
        if not self.tasks and self.position == self.find_exit():
            print(f"Agent reached the exit at {self.position} and won!")
            return True

        # If there are tasks to collect, move towards the closest task
        if self.tasks:
            # Find the closest task
            closest_task = min(self.tasks, key=lambda task: abs(self.position[0] - task[0]) + abs(self.position[1] - task[1]))
            self.position = self.move_towards(closest_task)
            if self.position == closest_task:
                self.tasks.remove(closest_task)  # Remove the task after visiting it
                print(f"Moved to {self.position}, collected task at {closest_task}.")
        
        # If no tasks are left, move towards the exit
        elif self.position != self.find_exit():
            exit_pos = self.find_exit()
            self.position = self.move_towards(exit_pos)
            print(f"Moved towards exit: {self.position}.")

        # Track the position as visited
        self.visited_positions.add(self.position)

        # If agent is stuck (no valid move), it will stay in the same position
        if self.position == self.find_start() and not self.get_neighbors(self.position):
            print("Agent is stuck! No valid move.")
            return True

        # Increment the step counter
        self.steps_taken += 1

        # Check if the agent has exceeded the max number of steps
        if self.steps_taken >= self.max_steps:
            print(f"Agent took too long (over {self.max_steps} steps). Stopping...")
            return True

        # Print the current grid state after each move
        self.print_grid()

        return False

    def find_exit(self):
        # Find the exit 'E' position
        for r in range(len(self.grid)):
            for c in range(len(self.grid[r])):
                if self.grid[r][c] == 'E':
                    return (r, c)
        return None

    def run(self):
        # Run the agent until it either wins or gets stuck or exceeds the step limit
        self.print_grid()  # Print the initial grid
        while True:
            print(f"Current position: {self.position}")
            if self.step():
                break


# Grid environment
grid = [
    ["#","#","#","#","#","#"],
    ["#","A",".","T",".","#"],
    ["#","#","#","#",".","#"],
    ["#","#","#","T",".","#"],
    ["#","E",".",".","#","#"],
    ["#","#","#","#","#","#"]
]

# Create agent and run
agent = ReflexAgent(grid, max_steps=30)
agent.run()
