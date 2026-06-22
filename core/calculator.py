import ast
import operator

# Словарь поддерживаемых операторов
operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}

def eval_expt(node):
    # если узел это число
    if isinstance(node, ast.Constant):
        return node.value
    # если узел это операция
    elif isinstance(node, ast.BinOp):
        left_val = eval_expt(node.left)
        right_val = eval_expt(node.right)
        op_type = type(node.op)

        if op_type in operators:
            if right_val == 0 or left_val == 0:
                return ValueError("Деление на ноль невозможно")
            return operators[op_type](left_val, right_val)
        else:
            raise ValueError(f"Оператор {op_type} не поддерживается")
        
    raise ValueError("Недопустимое выражение")

def calculate(expression: str) -> float:
    tree = ast.parse(expression, mode='eval')
    return eval_expt(tree.body)