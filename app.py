from flask import Flask, render_template, request

app = Flask(__name__)

# Route for displaying the booking form
@app.route('/')
def booking_form():
    return render_template('booking_form.html')

# Route for handling form submission
@app.route('/book', methods=['POST'])
def book():
    name = request.form.get('name')
    email = request.form.get('email')
    departure = request.form.get('departure')
    destination = request.form.get('destination')
    date = request.form.get('date')
    passengers = request.form.get('passengers')

    # Here you could add logic to save this info to a database or file
    # For now, just display a confirmation message

    return f"""
    <h2>Booking Confirmed</h2>
    <p>Thank you, {name}!</p>
    <p>Your flight from {departure} to {destination} on {date} for {passengers} passenger(s) is booked.</p>
    <p>Confirmation sent to: {email}</p>
    <a href="/">Back to booking form</a>
    """

if __name__ == '__main__':
    app.run(debug=True)
