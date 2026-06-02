# 🧮 Advanced Python Calculator (Chaining Operations Mode)

Hey there! This is a console-based calculator application I built in Python. Instead of just doing a single calculation and closing, it mimics real-world calculators by letting you chain operations together using the previous result.

It was a great project to practice how functions return values (`return` mechanism) and how variables can be dynamically updated inside loops.

---

## 💡 How It Works

* **Continuous Calculation:** When you start the program, it asks you for an initial number. From there, it enters a loop where it continuously asks for a second number and an operator. The result of each calculation automatically becomes the starting number for your next operation.
* **Supported Operations:**
  * Addition (`+`)
  * Subtraction (`-`)
  * Multiplication (`*`)
  * Division (`/`)
  * Modulo/Remainder (`%`)
* **Zero Division Protection:** It includes a smart check for the `b == 0` condition during division. This prevents the program from crashing with a mathematical error if you accidentally try to divide by zero.
* **Exit Mechanism:** You can type `q` at any time to break the loop and safely exit the application.

---

## 💻 How to Run It

If you have Python installed on your machine, just open your terminal inside the project folder and run the following command:

```bash
python main.py

