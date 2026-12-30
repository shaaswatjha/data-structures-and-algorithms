import cmd
import sys


class Stack:
    def __init__(self):
        self._stack: list[int] = []

    def __len__(self) -> int:
        return len(self._stack)

    def push(self, val: int) -> None:
        self._stack.append(val)

    def pop(self) -> int:
        if self._stack:
            return self._stack.pop()
        raise IndexError("Can't pop from empty stack.")

    def peek(self) -> int | None:
        return self._stack[-1] if self._stack else None

    def is_empty(self) -> bool:
        return not self._stack


class StackCLI(cmd.Cmd):
    intro = "Welcome to Stack CLI! Type help or ? to list commands."
    prompt = "# "

    def __init__(self, stack: Stack):
        super().__init__()
        self.stack = stack

    def cmdloop(self, intro=None):
        try:
            super().cmdloop(intro)
        except KeyboardInterrupt:
            print("\nInterrupted. Exiting...")

    def emptyline(self) -> None:
        """Override emptyline so that commands are not executed accidentally."""
        return

    def do_push(self, args: str) -> None:
        """Push an integer onto the stack.

        Usage: push <integer>
        """
        values = args.split()
        if len(values) != 1:
            print("Usage: push <integer>")
            return

        try:
            value = int(values[0])
            self.stack.push(value)
            print(f"Successfully pushed {value} to stack.")
        except ValueError:
            print("Please provide a valid integer.")

    def do_pop(self, args: str) -> None:
        """Pops and displays the top element from the stack provided that the stack is not empty."""
        try:
            popped = self.stack.pop()
            print(f"Popped element {popped} from stack.")
        except IndexError as exc:
            print(exc)

    def do_peek(self, args: str) -> None:
        """Displays the top element of the stack that the stack is not empty."""
        top = self.stack.peek()
        if top is not None:
            print(f"Element at top of stack: {top}")
        else:
            print("Stack is currently empty.")

    def do_empty(self, args: str) -> None:
        """Displays whether the stack is empty or not."""
        if self.stack.is_empty():
            print("Stack is currently empty.")
        else:
            print("Stack is currently not empty.")

    def do_size(self, args: str) -> None:
        """Displays the number of elements in the stack."""
        print(f"Stack contains {len(self.stack)} element(s).")

    def do_exit(self, args: str) -> bool:
        """Exit the Stack CLI program."""
        print("Exiting...")
        return True


def main():
    stack = Stack()
    cli = StackCLI(stack)
    cli.cmdloop()


if __name__ == "__main__":
    sys.exit(main())
