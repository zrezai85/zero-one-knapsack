#app.py 
from flask import Flask, render_template, request
from knapsack import knapsack_dp


app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        try:
            weights_input = request.form.get('weights')
            values_input = request.form.get('values')
            capacity = int(request.form.get('capacity'))
            weights = [int(x.strip()) for x in weights_input.split(',')]
            values = [int(x.strip()) for x in values_input.split(',')]
            if len(weights) != len(values):
                error = "Weights and values must have the same length"
            elif capacity < 0:
                error = "Knapsack capacity cannot be negative"
            else:
                max_val, selections = knapsack_dp(weights, values, capacity)
                items_info = []
                for i in range(len(weights)):
                    items_info.append({
                        'index': i + 1,
                        'weight': weights[i],
                        'value': values[i],
                        'selected': selections[i]
                    })
                result = {
                    'max_value': max_val,
                    'items': items_info,
                    'selections': selections
                }
        except ValueError:
            error = "Please enter the input values correctly using numbers only"

            
    return render_template('index.html', result=result, error=error)    

if __name__ == '__main__':
    app.run(debug=True)


   
