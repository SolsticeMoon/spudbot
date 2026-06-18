from functions.run_python import run_python_file


print("Run main.py:")
print(run_python_file("calculator", "main.py"))

print("\nRun main.py with expression:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("\nRun tests.py:")
print(run_python_file("calculator", "tests.py"))

print("\nRun ../main.py:")
print(run_python_file("calculator", "../main.py"))

print("\nRun nonexistent.py:")
print(run_python_file("calculator", "nonexistent.py"))

print("\nRun lorem.txt:")
print(run_python_file("calculator", "lorem.txt"))