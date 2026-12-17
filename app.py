def calculate_sum(a, b):
    return a - b


def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print("CI/CD Python loyihasi ishga tushdi!")
    print("Yig'indi:", calculate_sum(10, 20))
    print("O'rtacha:", calculate_average([10, 20, 30]))
