import sys

def factorial(n):
    if n < 0:
        return 'Factorial not defined for negative numbers'
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        try:
            num = int(sys.argv[1])
            result = factorial(num)
            print(f'Factorial of {num} is {result}')
        except ValueError:
            print('Please provide a valid integer')
    else:
        print('Please provide a number as argument')