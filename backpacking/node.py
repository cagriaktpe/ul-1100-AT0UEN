class Node:
    def __init__(self, level, profit, bound, weight, selected_items=None):
        self.level = level              
        self.profit = profit            
        self.bound = bound              
        self.weight = weight            
        self.selected_items = selected_items or []  