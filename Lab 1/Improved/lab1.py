from typing import Dict, List, Set, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import logging

@dataclass
class Task:
    task_id: str
    name: str
    dependencies: List[str]
    duration: int
    resources_needed: List[str]
    start_date: Optional[datetime] = None
    earliest_start: Optional[int] = None

class TaskManagerError(Exception):
    """Custom exception for task management errors"""
    pass

class TaskManager:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.resources: Dict[str, int] = {}  # resource_name: available_count
        self._earliest_start_cache: Dict[str, int] = {}
        
    def add_task(self, task_id: str, name: str, dependencies: List[str], 
                 duration: int, resources_needed: List[str]) -> None:
        """Add a task with proper validation"""
        # Input validation
        if not task_id or not isinstance(task_id, str):
            raise TaskManagerError("Task ID must be a non-empty string")
        if task_id in self.tasks:
            raise TaskManagerError(f"Task {task_id} already exists")
        if duration <= 0:
            raise TaskManagerError("Duration must be positive")
        if not name or not isinstance(name, str):
            raise TaskManagerError("Task name must be a non-empty string")
            
        # Validate dependencies exist
        for dep in dependencies:
            if dep not in self.tasks and dep != task_id:
                logging.warning(f"Dependency {dep} for task {task_id} not found")
                
        task = Task(task_id, name, dependencies, duration, resources_needed)
        self.tasks[task_id] = task
        
        # Clear cache when tasks change
        self._earliest_start_cache.clear()
        
        logging.info(f"Added task {task_id} with {len(dependencies)} dependencies")
        
    def detect_circular_dependencies(self) -> bool:
        """Efficient cycle detection using DFS with coloring"""
        WHITE, GRAY, BLACK = 0, 1, 2
        colors = {task_id: WHITE for task_id in self.tasks}
        
        def has_cycle(task_id: str) -> bool:
            if colors[task_id] == GRAY:  # Back edge - cycle detected
                return True
            if colors[task_id] == BLACK:  # Already processed
                return False
                
            colors[task_id] = GRAY
            for dep in self.tasks[task_id].dependencies:
                if dep in self.tasks and has_cycle(dep):
                    return True
            colors[task_id] = BLACK
            return False
            
        for task_id in self.tasks:
            if colors[task_id] == WHITE and has_cycle(task_id):
                return True
        return False
        
    def calculate_earliest_start(self, task_id: str) -> int:
        """Calculate earliest start time with memoization"""
        if task_id not in self.tasks:
            raise TaskManagerError(f"Task {task_id} not found")
            
        if task_id in self._earliest_start_cache:
            return self._earliest_start_cache[task_id]
            
        task = self.tasks[task_id]
        if not task.dependencies:
            self._earliest_start_cache[task_id] = 0
            return 0
            
        max_end = 0
        for dep in task.dependencies:
            if dep in self.tasks:
                dep_start = self.calculate_earliest_start(dep)
                dep_end = dep_start + self.tasks[dep].duration
                max_end = max(max_end, dep_end)
                
        self._earliest_start_cache[task_id] = max_end
        return max_end
        
    def get_critical_path(self) -> List[str]:
        """Find the longest path through the project"""
        if self.detect_circular_dependencies():
            raise TaskManagerError("Cannot calculate critical path: circular dependencies detected")
            
        # Find tasks with no successors (end tasks)
        successors = {task_id: [] for task_id in self.tasks}
        for task_id, task in self.tasks.items():
            for dep in task.dependencies:
                if dep in successors:
                    successors[dep].append(task_id)
                    
        end_tasks = [task_id for task_id, succ in successors.items() if not succ]
        
        if not end_tasks:
            return []
            
        # Find the end task with the latest finish time
        latest_end_task = max(end_tasks, 
                            key=lambda t: self.calculate_earliest_start(t) + self.tasks[t].duration)
        
        # Backtrack to find critical path
        def find_path(task_id: str) -> List[str]:
            task = self.tasks[task_id]
            if not task.dependencies:
                return [task_id]
                
            # Find the dependency that determines our start time
            task_start = self.calculate_earliest_start(task_id)
            critical_dep = None
            for dep in task.dependencies:
                if dep in self.tasks:
                    dep_end = self.calculate_earliest_start(dep) + self.tasks[dep].duration
                    if dep_end == task_start:
                        critical_dep = dep
                        break
                        
            if critical_dep:
                return find_path(critical_dep) + [task_id]
            return [task_id]
            
        return find_path(latest_end_task)