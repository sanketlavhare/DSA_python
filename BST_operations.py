
class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class resultmanagement:
    def __init__(self):
        self.root = None

    # Insert values
    def insertscores(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root

            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return

                    temp = temp.left

                else:
                    if temp.right is None:
                        temp.right = new_node
                        return

                    temp = temp.right

    # Display in ascending order
    def ascendingscore(self, rt):
        if rt is None:
            return

        self.ascendingscore(rt.left)
        print(rt.data, end=" ")
        self.ascendingscore(rt.right)

    # Find minimum and maximum score
    def min_max_score(self, rt):
        if rt is None:
            return

        temp = rt

        while temp.left:
            temp = temp.left

        print("\nLowest score : ", temp.data)

        temp = rt

        while temp.right:
            temp = temp.right

        print("\nHighest score : ", temp.data)

    # Count scores above 50
    def countabove(self, rt):
        if rt is None:
            return 0

        count = 0

        if rt.data > 50:
            count = 1

        return (
            count
            + self.countabove(rt.left)
            + self.countabove(rt.right)
        )

    # Search score
    def searchscore(self, value):
        temp = self.root

        while temp is not None:
            if temp.data == value:
                return True

            elif value < temp.data:
                temp = temp.left

            else:
                temp = temp.right

        return False

    # Find average score
    def calculatesum(self, rt):
        if rt is None:
            return 0

        return (
            rt.data
            + self.calculatesum(rt.left)
            + self.calculatesum(rt.right)
        )

    def countstuudents(self, rt):
        if rt is None:
            return 0

        return (
            1
            + self.countstuudents(rt.left)
            + self.countstuudents(rt.right)
        )


# Main program
result = resultmanagement()

# Insert student scores
result.insertscores(Node(45))
result.insertscores(Node(78))
result.insertscores(Node(32))
result.insertscores(Node(89))
result.insertscores(Node(56))
result.insertscores(Node(92))
result.insertscores(Node(67))
result.insertscores(Node(34))
result.insertscores(Node(85))
result.insertscores(Node(73))
result.insertscores(Node(61))
result.insertscores(Node(98))

# Display scores in ascending order
print("Score in ascending order: ")
result.ascendingscore(result.root)

# Display minimum and maximum scores
result.min_max_score(result.root)

# Count scores above 50
print("\nCount above 50: ", result.countabove(result.root))

# Search for a score
search = int(input("\nEnter score to search: "))

if result.searchscore(search):
    print("Score found")
else:
    print("Score not found")

# Calculate average score
total = result.calculatesum(result.root)
count = result.countstuudents(result.root)

average = total / count

print("\nAverage score: ", average)
