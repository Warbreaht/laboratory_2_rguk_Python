def calc(expr):
    operation = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
    }

    tokens = expr.split()
    result = int(tokens.pop(0))

    while len(tokens) > 0:
        op = tokens.pop(0)
        next_num = int(tokens.pop(0))

        try:
            result = operation[op](result, next_num)
        except KeyError:
            print(f"Error: unknown operation: {op}")
            return None
        except ZeroDivisionError:
            print("Error: division by zero")
            return None

    return result


user_res = input(
    "The following operations are supported:\n1. + addition\n2. - subtraction\n3. / division\n4. * multiplication\nEnter an expression: "
)
print("result:", calc(user_res))

# создается словарь из операцией
# потом разбор строки на составляющие
# изымается первая цифра, теперь первым стоит операция
# ПОКА в списке есть элементы
#   изымается операция, теперь стоит цифра, она тоже изымается
#
#   создается блок кода try-except:
#       result равен ключу в словаре и передаваемых цифр.
#       и обрабатываются краевые случаи.
# возращает result.
#
