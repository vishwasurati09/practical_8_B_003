from flask import Flask, render_template, request

app = Flask(__name__)

def generate_patterns(symbol, rows):
    half = []
    full = []

    # Half Pyramid
    for i in range(1, rows + 1):
        half.append((symbol + " ") * i)

    # Full Pyramid
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        stars = symbol * (2 * i - 1)
        full.append(spaces + stars)

    return half, full

@app.route('/', methods=['GET', 'POST'])
def index():
    half = full = None

    if request.method == 'POST':
        symbol = request.form['symbol']
        rows = int(request.form['rows'])
        half, full = generate_patterns(symbol, rows)

    return render_template('index.html', half=half, full=full)

if __name__ == '__main__':
    app.run(debug=True)