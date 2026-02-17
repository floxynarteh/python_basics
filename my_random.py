import random

def RandomNumberGenerator(value1,value2,value3):
    if (value1 > value3):
        print('Your final value should be greater than the range')
    if(value3 < value2):
        print('Error')
    else:
        for i in range(value1):
            print(random.randint(value2,value3));


num1 = int(input('Enter a value for the range:'));
num2 = int(input('Enter an initial value:'));
num3 = int(input('Enter a finial value:'));


RandomNumberGenerator(num1,num2,num3);


