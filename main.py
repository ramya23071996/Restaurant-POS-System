import db
import gui_main

def main():
    db.setup_database()
    db.init_sample_data()
    gui_main.run_app()

if __name__ == "__main__":
    main()
