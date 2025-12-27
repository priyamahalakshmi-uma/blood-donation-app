from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store donors in a list
donors = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/donor')
def donor():
    return render_template('donor.html', donors=donors)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Collect all form data
        name = request.form.get('name', '')
        blood_group = request.form.get('blood_group', '')
        contact = request.form.get('contact', '')
        location = request.form.get('location', '')
        quantity = request.form.get('quantity', '')
        drunk = request.form.get('drunk', '')
        illness = request.form.get('illness', '')
        menstruation = request.form.get('menstruation', '')
        pregnant = request.form.get('pregnant', '')

        # Eligibility check
        if drunk.lower() == 'yes' or illness.lower() == 'yes' or menstruation.lower() == 'yes' or pregnant.lower() == 'yes':
            eligible = "No"
        else:
            eligible = "Yes"

        # Append donor info to the donors list
        donors.append({
            'name': name,
            'blood_group': blood_group,
            'contact': contact,
            'location': location,
            'quantity': quantity,
            'drunk': drunk,
            'illness': illness,
            'menstruation': menstruation,
            'pregnant': pregnant,
            'eligible': eligible
        })

        return redirect(url_for('home'))

    return render_template('register.html')


if __name__ == '__main__':
    app.run(debug=True)
