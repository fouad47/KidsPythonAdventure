# --- The Smart Magic Box ---

from typing import TypeVar, Generic

# We create a "Variable Type" (Imagine this is a placeholder)
T = TypeVar('T')

# This box can hold ANY type (T), but it will remember what it is!
class MagicBox(Generic[T]):
    def __init__(self, item: T):
        self.item = item

    def get_item(self) -> T:
        return self.item

# --- Let's create some boxes ---

# A box for Strings (Text)
string_box = MagicBox[str]("Magic Wand")
print("Box 1 contains a string:", string_box.get_item())

# A box for Integers (Numbers)
number_box = MagicBox[int](100)
print("Box 2 contains a number:", number_box.get_item())

# This is like having one blueprint that works for ANY kind of material!
