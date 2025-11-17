from queue import Queue
from item import Item
from node import Node

def compare_items(item1, item2):
    ratio1 = float(item1.value) / item1.weight
    ratio2 = float(item2.value) / item2.weight
    return ratio1 > ratio2

def calculate_bound(node, item_count, max_weight, items):
    if node.weight >= max_weight:
        return 0

    profit_bound = node.profit
    next_item = node.level + 1
    total_weight = int(node.weight)

    while next_item < item_count and total_weight + int(items[next_item].weight) <= max_weight:
        total_weight += int(items[next_item].weight)
        profit_bound += items[next_item].value
        next_item += 1

    # Fractional backpacking addition
    if next_item < item_count:
        profit_bound += int((max_weight - total_weight) * items[next_item].value / items[next_item].weight)

    return profit_bound

def backpacking_branch_bound(max_weight, items, item_count):
    # Sorting items by value-to-weight ratio
    items.sort(key=lambda x: float(x.value) / x.weight, reverse=True)

    queue = Queue()
    root = Node(level=-1, profit=0, bound=0, weight=0, selected_items=[])
    queue.put(root)

    max_profit = 0
    best_items = []

    while not queue.empty():
        current_node = queue.get()

        # If it's a leaf node, skip
        if current_node.level == item_count - 1:
            continue

        # Create child node by including the next item
        next_level = current_node.level + 1
        next_item_obj = items[next_level]

        included_items = current_node.selected_items.copy()
        included_items.append(next_level)
        node_with_item = Node(
            level=next_level,
            profit=current_node.profit + next_item_obj.value,
            bound=0,
            weight=current_node.weight + next_item_obj.weight,
            selected_items=included_items
        )

        if node_with_item.weight <= max_weight and node_with_item.profit > max_profit:
            max_profit = node_with_item.profit
            best_items = node_with_item.selected_items

        node_with_item.bound = calculate_bound(node_with_item, item_count, max_weight, items)
        if node_with_item.bound > max_profit:
            queue.put(node_with_item)

        # Create child node without including the next item
        node_without_item = Node(
            level=next_level,
            profit=current_node.profit,
            bound=0,
            weight=current_node.weight,
            selected_items=current_node.selected_items.copy()
        )

        node_without_item.bound = calculate_bound(node_without_item, item_count, max_weight, items)
        if node_without_item.bound > max_profit:
            queue.put(node_without_item)

    print(f'Maximum possible profit = {max_profit}')
    print(f'Selected items:')
    total_selected_weight = 0
    for i in best_items:
        print(f'  Item {i + 1}: Weight = {items[i].weight}, Value = {items[i].value}')
        total_selected_weight += items[i].weight
    print(f'Total weight: {total_selected_weight}')

if __name__ == '__main__':
    max_weight = 40
    items = [
        Item(10, 70),
        Item(20, 60),
        Item(25, 80)
    ]
    item_count = len(items)
    backpacking_branch_bound(max_weight, items, item_count)