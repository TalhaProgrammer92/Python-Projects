from enum import Enum

class Sign(Enum):
    PLUS = '+'
    MINUS = '-'
    MULTIPLY = '*'
    DIVIDE = '/'

class Variable:
    def __init__(self, constant: float, power: int = 0):
        # print(f"Data: {constant}, {power}")
        self.__constant = constant
        self.__power = power
        # print(f"Stored: {self.__constant}, {self.__power}")

    def get_result(self, value):
        return self.__constant * pow(value, self.__power)

    def __repr__(self):
        if self.__power == 0:
            return self.__constant
        elif self.__power == 1:
            return f"{self.__constant}x"
        
        return f"{self.__constant}x^{self.__power}"

class Function:
    def __init__(self):
        self.__vars: list[tuple[Sign | Variable]] = []

    @property
    def expression(self):
        return self.__vars

    def add_variable(self, constant, power = 0, sign = Sign.PLUS):
        var = Variable(constant, power)
        self.__vars.append((sign, var))

    def __repr__(self):
        expression_str = ''

        for i in range(len(self.expression)):
            var = self.expression[i]

            sign = var[0].value if i > 0 and var[0] != Sign.PLUS else '\b'

            expression_str += f"{sign} {var[1].__repr__()}"

        return "f(x) = " + expression_str

def solve(func: Function, value):
    result = 0
    
    for var in func.expression:
        match var[0]:
            case Sign.PLUS:
                result += var[1].get_result(value)
            case Sign.MINUS:
                result -= var[1].get_result(value)
            case Sign.MULTIPLY:
                result *= var[1].get_result(value)
            case Sign.DIVIDE:
                result /= var[1].get_result(value)

    return result

def is_continuous(func: Function):
    a = solve(func, 1)
    b = solve(func, 2)

    return bool(a < 0 or b < 0)

def get_root(func: Function):
    if not is_continuous(func):
        return

    result = solve(func, 1.5)
    
    while result != 0:
        pass

    return result

if __name__ == '__main__':
    fx = Function()

    fx.add_variable(1, 3)
    fx.add_variable(1.1, 2, Sign.MINUS)
    fx.add_variable(4, 1)
    fx.add_variable(constant=4.4, sign=Sign.MINUS)

    print(fx)
