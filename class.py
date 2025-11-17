def print_table(data):
    # Calculate maximum column widths
    column_widths = [0] * len(data[0]) if data else []
    for row in data:
        for i, item in enumerate(row):
            column_widths[i] = max(column_widths[i], len(str(item)))

    # Print header separator (optional)
    if data:
        print("-" * (sum(column_widths) + len(column_widths) * 3 - 1)) # Adjust for spacing

    # Print data rows
    for row in data:
        formatted_row = []
        for i, item in enumerate(row):
            formatted_row.append(str(item).ljust(column_widths[i]))
        print("| " + " | ".join(formatted_row) + " |")

    # Print footer separator (optional)
    if data:
        print("-" * (sum(column_widths) + len(column_widths) * 3 - 1))

# Example usage:
my_2d_list = [
    ["Name", "Age", "City"],
    ["Alice", 30, "New York"],
    ["Bob", 24, "London"],
    ["Charlie", 35, "Paris"]
]

print_table(my_2d_list)