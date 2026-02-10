#!/usr/bin/env python3
from typing import Tuple, List, Any


class Stack:
    """LIFO stack convenience wrapper for maze traversal.

    Attributes
    ----------
    items : list
        Underlying container storing pushed elements.
    """
    def __init__(self) -> None:
        """Initialize an empty stack container.

        Parameters
        ----------
        None

        Returns
        -------
        None
            This constructor returns ``None``.
        """
        self.items: List[Any] = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack.

        Parameters
        ----------
        item : Any
            Element to append to the top of the stack.
        """
        self.items.append(item)

    def pop(self) -> None:
        """Remove and discard the top item if present.

        Parameters
        ----------
        None

        Returns
        -------
        None
            This method returns ``None``.
        """
        if not self.is_empty():
            self.items.pop()

    def peek(self) -> Tuple[int, int] | None:
        """Return the top item without removing it.

        Returns
        -------
        Any or None
            Top element if present; otherwise ``None``.
        """
        return self.items[-1] if not self.is_empty() else None

    def is_empty(self) -> bool:
        """Check whether the stack has no items.

        Returns
        -------
        bool
            ``True`` when empty, else ``False``.
        """
        return len(self.items) == 0
