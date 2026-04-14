from app import db, login_manager
from flask_login import UserMixin
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id            = db.Column(db.Integer, primary_key=True)
    username      = db.Column(db.String(80),  unique=True, nullable=False)
    email         = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    full_name     = db.Column(db.String(120))
    role          = db.Column(db.String(20), default='teacher')   # admin | teacher
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.username}>'


class Department(db.Model):
    __tablename__ = 'departments'
    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(120), unique=True, nullable=False)
    code     = db.Column(db.String(20),  unique=True, nullable=False)
    students = db.relationship('Student', backref='department', lazy=True)
    subjects = db.relationship('Subject',  backref='department', lazy=True)


class Subject(db.Model):
    __tablename__ = 'subjects'
    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(120), nullable=False)
    code          = db.Column(db.String(20),  nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    teacher_id    = db.Column(db.Integer, db.ForeignKey('users.id'),       nullable=True)
    attendances   = db.relationship('Attendance', backref='subject', lazy=True)


class Student(db.Model):
    __tablename__ = 'students'
    id            = db.Column(db.Integer, primary_key=True)
    roll_no       = db.Column(db.String(30), unique=True, nullable=False)
    full_name     = db.Column(db.String(120), nullable=False)
    email         = db.Column(db.String(120))
    phone         = db.Column(db.String(20))
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    year          = db.Column(db.Integer, default=1)          # 1-4
    face_encoded  = db.Column(db.Boolean, default=False)      # has face data?
    face_image    = db.Column(db.String(256))                 # filename
    is_active     = db.Column(db.Boolean, default=True)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)
    attendances   = db.relationship('Attendance', backref='student', lazy=True)

    def __repr__(self):
        return f'<Student {self.roll_no} {self.full_name}>'


class Attendance(db.Model):
    __tablename__ = 'attendance'
    id          = db.Column(db.Integer, primary_key=True)
    student_id  = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    subject_id  = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    date        = db.Column(db.Date,    nullable=False, default=datetime.utcnow)
    time_in     = db.Column(db.Time,    nullable=True)
    status      = db.Column(db.String(10), default='present')  # present | absent | late
    method      = db.Column(db.String(20), default='face')     # face | manual
    confidence  = db.Column(db.Float,   nullable=True)         # face-rec confidence
    snapshot    = db.Column(db.String(256), nullable=True)     # recognition screenshot
    marked_by   = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint('student_id', 'subject_id', 'date', name='_student_subject_date_uc'),
    )
