from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

db = SQLAlchemy()


# Course Student
class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

    course = db.relationship(
        "Course", secondary="student_course", back_populates="student"
    )

    def __repr__(self):
        return f"Name: {self.name}"


# Course Table
class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))

    student = db.relationship(
        "Student", secondary="student_course", back_populates="course"
    )


# Join Table
student_course = db.Table(
    "student_course",
    db.Column("student_id", db.Integer, db.ForeignKey("student.id")),
    db.Column("course_id", db.Integer, db.ForeignKey("course.id")),
)


@app.route("/")
def home():
    return "Home Page"


if __name__ == "__main__":
    app.run(debug=True)
