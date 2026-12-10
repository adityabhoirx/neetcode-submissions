class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        for i in range(len(operations)):
            x = operations[i]
            length = len(scores)
            match x:
                case "+":
                    scores.append(scores[int(length - 1)] + scores[int(length - 2)])
                case "D":
                    scores.append(scores[int(length - 1)] * 2)
                case "C":
                    scores.pop()
                case _:
                    scores.append(int(x))

        total = 0
        for score in scores:
            total = total + score

        return total
