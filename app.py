import os
from flask import Flask, render_template, request

app = Flask(__name__, template_folder='templates')

def run_alignment(seq1, seq2, match, mismatch, gap, mode="global"):
    n, m = len(seq1), len(seq2)
    matrix = [[0] * (m + 1) for _ in range(n + 1)]
    
    if mode == "global":
        for i in range(1, n + 1): matrix[i][0] = i * gap
        for j in range(1, m + 1): matrix[0][j] = j * gap

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score = match if seq1[i-1] == seq2[j-1] else mismatch
            diag = matrix[i-1][j-1] + score
            up = matrix[i-1][j] + gap
            left = matrix[i][j-1] + gap
            
            if mode == "global":
                matrix[i][j] = max(diag, up, left)
            else:
                matrix[i][j] = max(0, diag, up, left)
    return matrix

@app.route('/', methods=['GET', 'POST'])
def index():
    results = None
    if request.method == 'POST':
        s1 = request.form.get('seq1', '').upper().strip()
        s2 = request.form.get('seq2', '').upper().strip()
        m = int(request.form.get('match', 2))
        mm = int(request.form.get('mismatch', -1))
        g = int(request.form.get('gap', -2))
        
        if s1 and s2:
            results = {
                "seq1": ["-"] + list(s1),
                "seq2": ["-"] + list(s2),
                "global": run_alignment(s1, s2, m, mm, g, "global"),
                "local": run_alignment(s1, s2, m, mm, g, "local")
            }
    return render_template('index.html', results=results)