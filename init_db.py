from app import db

if __name__ == "__main__":
    print("Creating database tables...")
    db.create_all()
    print("Done! You can now open demo_charitycrm.db in DB Browser.")
