def objective(x):
    return x**4 - 4 * x**2 + x


def gradient(x):
    return 4 * x**3 - 8 * x + 1


learning_rate = 0.01   
initial_x = 2          
num_iterations = 100   


x = initial_x

for step in range(num_iterations):
    grad = gradient(x)               
    x -= learning_rate * grad      
    print(f"Шаг {step + 1}: x ≈ {x:.5f}, f(x) ≈ {objective(x):.5f}")


print(f"Минимум функции достигается приблизительно при x ≈ {x:.5f}")