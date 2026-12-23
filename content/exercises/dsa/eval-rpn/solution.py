def eval_rpn(tokens: list[str]) -> int:
    operators = ["+", "-", "*", "/"]
    hold = []

    def parse_sign(left, right, sign):
        if sign == "+":
            return left + right
        elif sign == "-":
            return left - right
        if sign == "*":
            return left * right
        else:
            return int(left / right)

    for token in tokens:
        if token in operators:
            right = hold.pop()
            left = hold.pop()
            hold.append(parse_sign(left, right, token))
        else:
            hold.append(int(token))
    return hold[-1]
