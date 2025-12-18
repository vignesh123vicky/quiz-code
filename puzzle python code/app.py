from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

# List of puzzles
puzzles = [
    {"question": "Solve the following anagram: 'ERLOAIMECNOD' (Hint: It's related to the periodic table)", "answer": "Neon"},
    {"question": "What is the capital of France?", "answer": "Paris"},
    {"question": "What is the chemical symbol for water?", "answer": "H2O"},
    {"question": "Which planet is known as the Red Planet?", "answer": "Mars"},
    {"question": "What is 5 + 7?", "answer": "12"},
    {"question": "What is the speed of light (in vacuum) in km/s?", "answer": "299,792 kilometers per second"},
    # Add more puzzles here
]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Retrieve puzzle index and answer from the form
        puzzle_index = request.form.get("puzzle_index")
        user_answer = request.form.get("user_answer", "").strip()

        

        try:
            puzzle_index = int(puzzle_index)
        except ValueError:
            return "Error: Invalid puzzle index.", 400

        # Retrieve the puzzle based on the index
        puzzle = puzzles[puzzle_index]

        # Check the user's answer
        if user_answer.lower() == puzzle["answer"].lower():
            feedback = "✅ Correct! The answer is correct."
        else:
            feedback = f"❌ Incorrect! The correct answer is {puzzle['answer']}."

        # Render the results page
        return render_template("results.html", feedback=feedback, answer=puzzle["answer"])

    # On GET, display a random puzzle
    puzzle_index = random.randint(0, len(puzzles) - 1)
    puzzle = puzzles[puzzle_index]

    # Render the puzzle page
    return render_template("index.html", puzzle=puzzle, puzzle_index=puzzle_index)

if __name__ == "__main__":
    app.run(debug=True)
