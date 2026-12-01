#include <iostream>
using namespace std;

// Function to add two numbers
extern "C" int add_numbers(int a, int b) {
    return a + b;
}

// Function to subtract two numbers
extern "C" int subtract_numbers(int a, int b) {
    return a - b;
}

int main() {

    int num1 = 20;
    int num2 = 10;

    int sum = add_numbers(num1, num2);
    int difference = subtract_numbers(num1, num2);

    cout << "C++ Program Execution" << endl;
    cout << "---------------------" << endl;

    cout << "First Number: " << num1 << endl;
    cout << "Second Number: " << num2 << endl;

    cout << "Addition: " << sum << endl;
    cout << "Subtraction: " << difference << endl;

    cout << "Program executed successfully!" << endl;

    return 0;
}