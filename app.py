from flask import Flask,render_template,redirect,session,request, make_response,send_file
from db import Base,SessionLocal,engine
from werkzeug.security import generate_password_hash,check_password_hash
from reportlab.pdfgen import canvas
from io import BytesIO
import models
import ai
import PyPDF2
import docx
import json
import os
from dotenv import load_dotenv

app=Flask(__name__)

load_dotenv()
app.secret_key=os.getenv("flask_secret_key") #searches as text and retrievs its value

Base.metadata.create_all(bind=engine)

@app.route('/')
def home():
    if "user" in session:
        return redirect("/dashboard")
    return redirect("/login")

@app.route('/signup',methods=["GET","POST"])
def signup():
    db=SessionLocal()
    if request.method=="POST":
        email=request.form.get("email")
        password=request.form.get("password") #expects the name of the HTML form field as a string.
        hashed_password=generate_password_hash(password)

        existing_user=db.query(models.User).filter_by(email=email).first()
        if existing_user:
            return "User already exists"
        user=models.User(email=email,password=hashed_password)
        # create the user with it email store in eamil col and with hashed pass store in pass column
        db.add(user) 
        db.commit()

        return redirect("/login")
    return render_template("signup.html")
@app.route('/login',methods=["POST","GET"])
def login():
    db=SessionLocal()
    if request.method=="POST":
        email=request.form.get("email")
        password=request.form.get("password")

        user=db.query(models.User).filter_by(email=email).first()
        if user and check_password_hash(user.password,password):
            # yaha if user exists and user hashed password jo signup pe kiya vo user 
            # ke password se match karaha hai kya(vo user k naam se save hua hai so user.pass)
            session["user"]=user.email
            return redirect("/dashboard")
        return "invalid credentials , signup first" 
    return render_template("login.html")

@app.route('/dashboard',methods=["POST","GET"])
def dashboard():
    if "user" not in session:
        return redirect('/login')
    result=None

    if request.method=="POST":
        user_goal=request.form.get("role")
        resume_text=request.form.get("resume")
        resume_file=request.files.get("file")
        job_description=request.form.get("job_desc")

        if resume_file and resume_file.filename !="":
            if resume_file.filename.lower().endswith(".pdf"):
                try:
                    pdf_reader=PyPDF2.PdfReader(resume_file)
                    text=""
                    for page in pdf_reader.pages:
                        text+=page.extract_text() or ""

                    resume_text=text
                except Exception as e:
                    result={"Error":f"PDF error:{str(e)}"}
            elif resume_file.filename.lower().endswith(".docx"):
                try:
                    docx_reader=docx.Document(resume_file)
                    text=""
                    for para in docx_reader.paragraphs:
                        text+= para.text+"\n" 

                    resume_text=text
                except Exception as e:
                    result={"Error":f"docx error:{str(e)}"}  

        if resume_text and user_goal and job_description:
            # saving the result in database
            try:
                result=ai.analyze_resume(resume_text,user_goal,job_description)    #coz we imported this func from ai
                db=SessionLocal()
                user=db.query(models.User).filter_by(email=session["user"]).first () 
                # create a new report record in database
                report=models.Report(
                    user_id=user.id,
                    resume_text=resume_text,
                    report=json.dumps(result)
                )
                db.add(report)
                db.commit()  
                db.close()
            except Exception as e:
                result={"error":f"AI error : {str(e)}"}    
        return render_template(
            "dashboard.html",
            user=session["user"],
            result=result
            )
    return render_template("dashboard.html")

@app.route("/download-report")
def download_report():
    if "user" not in session:
        return redirect("/login")
    db=SessionLocal()
    user=db.query(models.Report).filter_by(email=session["user"]).first()
    report=db.query(models.Report).filter_by(user_id=user.id).order_by(models.Report.id.desc()).first()
    if not report:
        return "No report found. please analyze your resume first"
    result=json.loads(report.report)
    buffer=BytesIO()
    c=canvas.Canvas(buffer)
    c.drawString(100,750,"AI resume analysis report")
    c.drawString(100,700,"Your AI resume analysis will appear here")
    c.save()
    buffer.seek(0)
    return send_file(
        buffer,
        as_attachment=True,
        download_name="download_report",
        mimetype="application/pdf"
    )
    


@app.route("/history")
def history():
    if "user" not in session:
        return redirect("/login")

    db=SessionLocal()
    user=db.query(models.User).filter_by(email=session["user"]).first()
    reports=db.query(models.Report).filter_by(user_id=user.id)

    #covert json string to dict
    parsed_reports=[]
    for r in reports:
        try:
            parsed_result=json.loads(r.report) 
        except:
            parsed_result=[]

        parsed_reports.append({
            "resume":r.resume_text,
            "result":parsed_result
        })
    return render_template("history.html",reports=parsed_reports )

@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect("/login")

if __name__=="__main__":
    app.run(debug=True)


