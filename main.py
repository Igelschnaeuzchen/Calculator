def calculator(problem):
    problem = problem.strip()
    if len(problem) > 0:
        if problem[0] == '-':
            problem = '0' + problem
    i = 0
    while i < (len(problem) - 1):
        if problem[i] == '(' and problem[i + 1] == '-':
            problem = problem[:(i+1)] + '0' + problem[(i+1):]
        i += 1
    i = 0
    while i < (len(problem) - 1):
        if problem[i].isdigit() and problem[i + 1] == '(':
            problem = problem[:(i + 1)] + '*' + problem[(i + 1):]
        i += 1

    symbols = ['+', '-', '*', '/', '^', '(', ')']
    elements = []
    now = []

    for e in problem:
        if e.isdigit():
            now.append(e)
        elif e in symbols:
            if len(now) > 0:
                elements.append(''.join(now))
                now.clear()
            elements.append(e)
        elif e == ' ':
            continue
        else:
            print('Недопустимые символы.')
            return None
    if len(now) > 0:
        elements.append(''.join(now))
        now.clear()

    amount_bracket = 0
    for e in elements:
        if e == '(':
            amount_bracket += 1
        elif e == ')':
            amount_bracket -= 1
            if amount_bracket < 0:
                print('Некорректная скобочная последовательность.')
                return None
    if amount_bracket > 0:
        print('Некорректная скобочная последовательность.')
        return None

    if len(elements) > 0:
        if not (elements[-1].isdigit() or elements[-1] == ')'):
            print('Незавершённое выражение.')
            return None

    i = 0
    while i < (len(elements) - 1):
        if elements[i] in symbols and elements[i + 1] in symbols:
            if elements[i] not in '()' and elements[i + 1] not in '()':
                print('Некорректная запись арифметических действий.')
                return None
        i += 1

    i = 0
    while i < (len(elements) - 1):
        if elements[i] == '(' and (not elements[i + 1].isdigit()):
            print('Некорректное начало вложенного выражения.')
            return None

        if elements[i] == ')' and elements[i + 1].isdigit():
            print('Беззнаковый множитель после скобочного выражения.')
            return None

        i += 1

    postfix = []
    stack = []

    for e in elements:
        if e.isdigit():
            postfix.append(int(e))
        elif e == '(':
            stack.append(e)
        elif e == ')':
            while True:
                now_element = stack.pop()
                if now_element == '(':
                    break
                else:
                    postfix.append(now_element)
        elif e in ['+', '-']:
            while True:
                if len(stack) > 0:
                    if stack[-1] in ['+', '-', '*', '/', '^']:
                        now_element = stack.pop()
                        postfix.append(now_element)
                    else:
                        break
                else:
                    break
            stack.append(e)
        elif e in ['*', '/']:
            while True:
                if len(stack) > 0:
                    if stack[-1] in ['*', '/', '^']:
                        now_element = stack.pop()
                        postfix.append(now_element)
                    else:
                        break
                else:
                    break
            stack.append(e)
        else:
            stack.append(e)

    while len(stack) > 0:
        now_element = stack.pop()
        postfix.append(now_element)

    for e in postfix:
        if str(e).isdigit():
            stack.append(e)
        elif str(e) == '+':
            num1 = stack.pop()
            num2 = stack.pop()
            stack.append(num2 + num1)
        elif str(e) == '-':
            num1 = stack.pop()
            num2 = stack.pop()
            stack.append(num2 - num1)
        elif str(e) == '*':
            num1 = stack.pop()
            num2 = stack.pop()
            stack.append(num2 * num1)
        elif str(e) == '/':
            num1 = stack.pop()
            num2 = stack.pop()
            if num1 == 0:
                print('Деление на ноль.')
                return None
            stack.append(num2 / num1)
        elif str(e) == '^':
            num1 = stack.pop()
            num2 = stack.pop()
            stack.append(num2 ** num1)

    answer = stack.pop()
    return answer


problem = input()
print(calculator(problem))
