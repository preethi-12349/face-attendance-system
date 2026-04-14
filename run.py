import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models import User, Student, Department, Subject, Attendance

app = create_app('development')

@app.shell_context_processor
def make_shell_context():
    return dict(db=db, User=User, Student=Student,
                Department=Department, Subject=Subject, Attendance=Attendance)

@app.template_global()
def now():
    from datetime import datetime
    return datetime.now()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database ready.")
        print("🌐 Open http://localhost:5000")
    app.run(debug=True, port=5000)
