The conversion is the validation: if float() raises, the row goes to the invalid list by id.
Valid rows get a new dict, so the caller's input is not mutated.
