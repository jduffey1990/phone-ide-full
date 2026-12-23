A class is a constructor function plus a prototype object.
An instance field like `next = 1` is installed on each new object while it is being constructed, so every ticket starts its own counter at 1.

A `static` field is assigned once, as a property of the constructor function itself, when the class definition is evaluated.
`Ticket.next` is the only copy.

Inside a static method called as `Ticket.reset()`, `this` is the class, so `this.next = 1` works there too.
Inside the constructor `this` is the new instance, so you have to name the class.

Rule of thumb: per-instance state in fields, per-class state in statics.
Make it `static #next` if outside code should not be able to reset or skip ids.
