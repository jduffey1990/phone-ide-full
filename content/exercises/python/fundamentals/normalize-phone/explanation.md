`re.sub(r'\D', '', ...)` deletes every character that is not a digit, so the length of what is left decides the case.
Returning the original input for anything else means bad data stays visible instead of being silently reshaped.
