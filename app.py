from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# บทเรียน
lessons = {
    1: "lesson1.html",
    2: "lesson2.html",
    3: "lesson3.html",
    4: "lesson4.html",
    5: "lesson5.html",
    6: "lesson6.html",
    7: "lesson7.html",
    8: "lesson8.html",
    9: "lesson9.html",
    10: "lesson10.html"
}

# Quiz ของแต่ละบทเรียน (คำถามง่าย)
quizzes = {
    1: {
        "question": "คอมพิวเตอร์คืออะไร?",
        "options": ["เครื่องมือช่วยงานและเล่นเกม", "สัตว์เลี้ยง", "อาหาร"],
        "answer": "เครื่องมือช่วยงานและเล่นเกม"
    },
    2: {
        "question": "ไฟล์เก็บข้อมูลอะไรได้บ้าง?",
        "options": ["รูป เพลง เอกสาร", "สัตว์ของเล่น", "สีของเสื้อผ้า"],
        "answer": "รูป เพลง เอกสาร"
    },
    3: {
        "question": "สิ่งสำคัญที่สุดเมื่อใช้อินเทอร์เน็ตคืออะไร?",
        "options": ["ความปลอดภัย", "เล่นเกมอย่างเดียว", "กินอาหาร"],
        "answer": "ความปลอดภัย"
    },
    4: {
        "question": "โปรแกรม Word ใช้ทำอะไร?",
        "options": ["สร้างเอกสาร", "เล่นเกม", "ฟังเพลง"],
        "answer": "สร้างเอกสาร"
    },
    5: {
        "question": "ทำไมต้องจัดโฟลเดอร์หลายชั้น?",
        "options": ["เพื่อเก็บไฟล์เป็นระเบียบ", "เพื่อเล่นเกม", "เพื่อวาดรูป"],
        "answer": "เพื่อเก็บไฟล์เป็นระเบียบ"
    },
    6: {
        "question": "เมื่อค้นหาอินเทอร์เน็ตควรทำอย่างไร?",
        "options": ["ใช้คำค้นเฉพาะเจาะจง", "เปิดทุกลิงก์", "ไม่ต้องระวัง"],
        "answer": "ใช้คำค้นเฉพาะเจาะจง"
    },
    7: {
        "question": "สิ่งสำคัญที่สุดในการใช้อีเมลคือ?",
        "options": ["ความปลอดภัย", "ส่งสแปม", "เล่นเกม"],
        "answer": "ความปลอดภัย"
    },
    8: {
        "question": "สเปรดชีตใช้ทำอะไร?",
        "options": ["เก็บตัวเลขและคำนวณ", "วาดรูป", "ฟังเพลง"],
        "answer": "เก็บตัวเลขและคำนวณ"
    },
    9: {
        "question": "โปรแกรมนำเสนอใช้ทำอะไร?",
        "options": ["สร้างสไลด์รายงาน", "เล่นเกม", "ฟังเพลง"],
        "answer": "สร้างสไลด์รายงาน"
    },
    10: {
        "question": "ทำไมต้องสำรองข้อมูล?",
        "options": ["เพื่อป้องกันข้อมูลสูญหาย", "เพื่อเล่นเกม", "เพื่อวาดรูป"],
        "answer": "เพื่อป้องกันข้อมูลสูญหาย"
    }
}

@app.route("/")
def home():
    return redirect(url_for('lesson', num=1))

@app.route("/lesson/<int:num>")
def lesson(num):
    if num < 1 or num > len(lessons):
        num = 1
    return render_template("lesson.html", lesson_number=num, total=len(lessons), lesson_file=lessons[num])

@app.route("/quiz/<int:num>", methods=["GET", "POST"])
def quiz(num):
    if num not in quizzes:
        return redirect(url_for('lesson', num=1))
    quiz_data = quizzes[num]
    result = None
    if request.method == "POST":
        answer = request.form.get("answer")
        if answer == quiz_data["answer"]:
            result = "ถูกต้อง! 🎉"
        else:
            result = f"ไม่ถูกต้อง 😢 คำตอบที่ถูกต้องคือ: {quiz_data['answer']}"
    return render_template("quiz.html", lesson_number=num, total=len(lessons), quiz=quiz_data, result=result)

if __name__ == "__main__":
    app.run(host='0.0.0.0',port=8888,debug=True)
