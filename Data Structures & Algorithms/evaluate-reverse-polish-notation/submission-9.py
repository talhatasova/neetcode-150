class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers = []
        operations = ["+","-","*","/"]
        def op(num1:int, num2: int, operation:str) -> int | None:
            if operation == "+":
                return num1+num2
            elif operation == "-":
                return num1-num2
            elif operation == "*":
                return num1*num2
            elif operation == "/":
                res = int(num1 // num2)
                return res if res >= 0 or num1%num2==0 else res+1
            else:
                return None

        for i in tokens:
            if i not in operations:
                numbers.append(i)
            else:
                operand2 = int(numbers.pop())
                operand1 = int(numbers.pop())
                numbers.append(op(operand1, operand2, i))
        
        return int(numbers[-1])