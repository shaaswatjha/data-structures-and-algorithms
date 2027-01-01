from __future__ import annotations

import cmd
import sys


class Node:
    def __init__(self, val: int, next: Node | None = None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self):
        self._head: Node | None = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    @staticmethod
    def _validate_position(position: int, max_position: int) -> int:
        if type(position) is not int:
            raise TypeError("Position must be non-negative integer.")
        if position < 0:
            raise ValueError("Position can't be negative.")
        if position > max_position:
            raise IndexError("Specified position is out of bounds.")

        return position

    def _get_node(self, position: int) -> Node:
        current = self._head

        for _ in range(position):
            current = current.next

        return current

    def insert(self, position: int, val: int) -> None:
        position = self._validate_position(position, self._size)

        if position == 0:
            self._head = Node(val, self._head)
            self._size += 1
            return

        previous_node = self._get_node(position - 1)

        previous_node.next = Node(val, previous_node.next)
        self._size += 1

    def delete(self, position: int) -> None:
        position = self._validate_position(position, self._size - 1)

        if position == 0:
            self._head = self._head.next
            self._size -= 1
            return

        previous_node = self._get_node(position - 1)

        previous_node.next = previous_node.next.next
        self._size -= 1

    def update(self, position: int, val: int) -> None:
        position = self._validate_position(position, self._size - 1)

        required_node = self._get_node(position)

        required_node.val = val

    def get_value(self, position: int) -> int:
        position = self._validate_position(position, self._size - 1)

        required_node = self._get_node(position)

        return required_node.val

    def search(self, target: int) -> int:
        current = self._head
        position = 0

        while current is not None:
            if current.val == target:
                return position

            current = current.next
            position += 1

        return -1

    def traverse(self) -> list[int]:
        current = self._head
        data = []

        while current is not None:
            data.append(current.val)
            current = current.next

        return data


class LLCLI(cmd.Cmd):
    intro = "Welcome to Linked List CLI! Type help or ? to list commands."
    prompt = "# "

    def __init__(self, ll: LinkedList):
        super().__init__()
        self.ll = ll

    def cmdloop(self, intro=None):
        try:
            super().cmdloop(intro)
        except KeyboardInterrupt:
            print("\nInterrupted. Exiting...")

    def emptyline(self) -> None:
        """Override emptyline so that commands are not executed accidentally."""
        return

    def do_insert(self, args: str) -> None:
        """Inserts a new node at the specified position.

        Usage: insert <position> <value>
        """
        args = args.split()

        if len(args) != 2:
            print("Usage: insert <position> <value>")
            return

        try:
            position = int(args[0])
            value = int(args[1])
            self.ll.insert(position, value)
            print(f"Inserted node at index position {position} with value {value}.")
        except (TypeError, ValueError, IndexError) as exc:
            print(exc)

    def do_delete(self, args: str) -> None:
        """Deletes the node at the specified position.

        Usage: delete <position>
        """
        args = args.split()
        
        if len(args) != 1:
            print("Usage: delete <position>")
            return

        try:
            position = int(args[0])
            self.ll.delete(position)
            print(f"Deleted node at index position {position}.")
        except (TypeError, ValueError, IndexError) as exc:
            print(exc)

    def do_update(self, args: str) -> None:
        """Updates the value of the node at the specified position.

        Usage: update <position> <value>
        """
        args = args.split()
        
        if len(args) != 2:
            print("Usage: update <position> <value>")
            return

        try:
            position = int(args[0])
            value = int(args[1])
            self.ll.update(position, value)
            print(f"Value of node at index position {position} updated to {value}.")
        except (TypeError, ValueError, IndexError) as exc:
            print(exc)

    def do_get_value(self, args: str) -> None:
        """Returns the value of the node at specified index position.

        Usage: get_value <position>
        """
        args = args.split()
        
        if len(args) != 1:
            print("Usage: get_value <position>")
            return

        try:
            position = int(args[0])
            value = self.ll.get_value(position)
            print(f"Value of node at index position {position} is: {value}")
        except (TypeError, ValueError, IndexError) as exc:
            print(exc)

    def do_search(self, args: str) -> None:
        """Returns the index position of the specified element if it exists in the linked list.

        Usage: search <target>
        """
        args = args.split()
        
        if len(args) != 1:
            print("Usage: search <target>")
            return

        try:
            target = int(args[0])
            position = self.ll.search(target)

            if position == -1:
                print("The element does not exist in the linked list.")
            else:
                print(f"The element was found at index position: {position}")
        except ValueError:
            print("The target must be an integer.")

    def do_traverse(self, args: str) -> None:
        """Traverses the linked list and displays the values each node contains."""
        print(self.ll.traverse())

    def do_size(self, args: str) -> None:
        """Displays the number of elements in the linked list."""
        print(f"The linked list contains {len(self.ll)} element(s).")

    def do_exit(self, args: str) -> bool:
        """Exit the Linked List CLI program."""
        print("Exiting...")
        return True


def main():
    ll = LinkedList()
    cli = LLCLI(ll)
    cli.cmdloop()


if __name__ == "__main__":
    sys.exit(main())
