import math
import ast
import operator

class Calculator:
    def __init__(self):
        self.memory = 0.0
        self.history = []
        self.plugins = {}

        # Allowed mathematical functions
        self.allowed_functions = {
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log10,
            'ln': math.log,
            'exp': math.exp,
            'pow': math.pow,
            'sqrt': math.sqrt,
        }

        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.BitXor: operator.xor,
            ast.USub: operator.neg,
        }

    def register_plugin(self, name, function):
        """
        Registers a new function plugin to extend the calculator.
        """
        self.plugins[name] = function
        self.allowed_functions[name] = function

    def memory_add(self, value):
        try:
            self.memory += float(value)
        except ValueError:
            pass

    def memory_subtract(self, value):
        try:
            self.memory -= float(value)
        except ValueError:
            pass

    def memory_recall(self):
        return self.memory

    def get_history(self):
        return self.history

    def evaluate(self, expression):
        if not expression:
            return ""

        try:
            # Parse the expression securely using AST
            tree = ast.parse(str(expression), mode='eval')
            result = self._eval_ast(tree.body)

            # Record in history
            self.history.append(f"{expression} = {result}")
            return result

        except ZeroDivisionError:
            return "Error: Division by zero"
        except SyntaxError:
            return "Error: Invalid syntax"
        except TypeError:
            return "Error: Invalid syntax"
        except ValueError as e:
            if "Variables not supported" in str(e):
                return "Error: Invalid syntax"
            return f"Error: {str(e)}"
        except Exception as e:
            if str(e).startswith("Error"):
                return str(e)
            return "Error: Invalid syntax"

    def _eval_ast(self, node):
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.BinOp):
            left = self._eval_ast(node.left)
            right = self._eval_ast(node.right)
            op = type(node.op)
            if op in self.operators:
                return self.operators[op](left, right)
            else:
                raise ValueError("Unsupported operator")
        elif isinstance(node, ast.UnaryOp):
            operand = self._eval_ast(node.operand)
            op = type(node.op)
            if op in self.operators:
                return self.operators[op](operand)
            else:
                raise ValueError("Unsupported operator")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
                if func_name in self.allowed_functions:
                    args = [self._eval_ast(arg) for arg in node.args]
                    return self.allowed_functions[func_name](*args)
            raise ValueError("Unsupported function")
        elif isinstance(node, ast.Name):
            # To support variables if needed, currently not supported
            raise ValueError("Variables not supported")
        else:
            raise TypeError("Unsupported expression type")
