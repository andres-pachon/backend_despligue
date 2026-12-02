from app import create_app

app = create_app()
# deploy approval check
if __name__ == "__main__":
    app.run(debug=True)
