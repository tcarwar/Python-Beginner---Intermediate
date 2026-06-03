while True:
    numbers = []
    number_of_inputs = int(input("Enter amount of numbers: "))

    for i in range(number_of_inputs):
        number = float(input("Enter number: "))
        numbers.append(number)

    operator = input("Enter operator (+, -, *, /) or 'exit' to quit: ")

    if operator == "+":
        answer = sum(numbers)
        print("Answer:", answer)

    elif operator == "-":
        answer = numbers[0]
        for num in numbers[1:]:
            answer -= num
        print("Answer:", answer)

    elif operator == "*":
        answer = 1
        for num in numbers:
            answer *= num
        print("Answer:", answer)

    elif operator == "/":
        try:
            answer = numbers[0]
            for num in numbers[1:]:
                answer /= num
            print("Answer:", answer)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")

    elif operator.lower() == "exit":
        print("Exiting...")
        break

    else:
        print("Invalid operator!")

    print()
    print("----------------------------------------------------------------------------------------------------------------------------")
    print()