from flask import Flask, render_template, jsonify, request
import mysql.connector

app = Flask(__name__)

# Function to connect to your MySQL database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",      # Ensure this matches your XAMPP/MySQL password
        database="EV_Charging_System"
    )

# Route to serve the HTML webpage
@app.route('/')
def home():
    return render_template('index.html')

# API Route to get all station data
@app.route('/api/stations', methods=['GET'])
def get_stations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Charging_Port")
    stations = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(stations)

# API Route to handle the booking action
@app.route('/api/book', methods=['POST'])
def book_port():
    data = request.json
    port_id = data.get('port_id')
    user_id = 1  # Hardcoded for now
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Update station status to 'Occupied'
    cursor.execute("UPDATE Charging_Port SET status = 'Occupied' WHERE port_id = %s", (port_id,))
    
    # Log the booking in the database
    cursor.execute("INSERT INTO Bookings (user_id, port_id) VALUES (%s, %s)", (user_id, port_id))
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"message": "Booking successful!"})

# Start the application
if __name__ == '__main__':
    app.run(debug=True)