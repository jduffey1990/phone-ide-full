`property` is a descriptor stored on the class under the name `nights`.
`obj.nights = v` finds that descriptor on the class and calls its setter.
`obj._nights = v` is a different name with no descriptor, so it is a plain write into the instance `__dict__`, and nothing checks it.

Assigning `self.nights = nights` in `__init__` routes construction through the same setter as every later change, so the rule lives in one place.

Rule of thumb: inside the class, write the public name everywhere except in the property's own getter and setter.
