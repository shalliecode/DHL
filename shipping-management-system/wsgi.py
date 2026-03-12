from app import app, socketio

if __name__ == "__main__":
    # Bind to all interfaces so the host can access the dev server
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)