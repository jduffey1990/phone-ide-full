A recursive flood goes one call deep per cell along its path, and Python stops at about 1,000 nested calls.
For a large island, keep the cells to visit in a list and count each one as it is popped.
