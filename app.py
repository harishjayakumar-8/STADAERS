from flask import Flask, render_template, flash, request, session, redirect, url_for, send_file
import mysql.connector

app = Flask(__name__)
app.config['DEBUG']
app.config['SECRET_KEY'] = 'abc'


def get_db_connection():
    return mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')


def ensure_detection_history_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detection_history (
            id BIGINT NOT NULL AUTO_INCREMENT,
            username VARCHAR(250) NOT NULL,
            detection_type VARCHAR(250) NOT NULL,
            confidence VARCHAR(50) NOT NULL,
            email_status VARCHAR(50) NOT NULL,
            sms_status VARCHAR(50) NOT NULL,
            snapshot VARCHAR(500) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (id)
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()


def fetch_detection_history(username=None, limit=20):
    try:
        ensure_detection_history_table()
        conn = get_db_connection()
        cursor = conn.cursor()
        if username:
            cursor.execute(
                "SELECT created_at, username, detection_type, confidence, email_status, sms_status, snapshot FROM detection_history WHERE username=%s ORDER BY id DESC LIMIT %s",
                (username, limit)
            )
        else:
            cursor.execute(
                "SELECT created_at, username, detection_type, confidence, email_status, sms_status, snapshot FROM detection_history ORDER BY id DESC LIMIT %s",
                (limit,)
            )
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Exception:
        return []


def log_detection_event(username, detection_type, confidence, email_status, sms_status, snapshot):
    try:
        ensure_detection_history_table()
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO detection_history (username, detection_type, confidence, email_status, sms_status, snapshot) VALUES (%s, %s, %s, %s, %s, %s)",
            (username, detection_type, confidence, email_status, sms_status, snapshot)
        )
        conn.commit()
        cursor.close()
        conn.close()
    except Exception:
        pass


@app.route("/")
def home():
    return render_template('index.html')


@app.route("/AdminLogin")
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route("/NewUser")
def NewUser():
    return render_template('NewUser.html')


@app.route("/Newuser", methods=['GET', 'POST'])
def Newuser():
    if request.method == 'POST':
        Name = request.form['name']
        Age = request.form['age']
        Gender = request.form['gender']
        Mobile = request.form['mobile']

        Email = request.form['email']

        Address = request.form['address']

        Username = request.form['username']
        Password = request.form['password']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES ('','" + Name + "','" + Gender + "','" + Age + "' , '" + Email + "','" + Mobile + "','" + Address + "','" + Username + "','" + Password + "')")
        conn.commit()
        conn.close()
        flash(' USER REGISTER SUCCESSFULLY')

    return render_template('UserLogin.html')


@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == 'admin':

            flash("LOGIN SUCCESSFULLY")

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb ")
            data1 = cur.fetchall()
            history = fetch_detection_history()
            return render_template('AdminHome.html', data=data1, history=history)

        else:
            flash("UserName Or Password Incorrect!")
            return render_template('AdminLogin.html')


@app.route("/UserLogin")
def UserLogin():
    return render_template('UserLogin.html')


@app.route("/Adminhome")
def Adminhomee():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM  regtb ")
    data1 = cur.fetchall()
    history = fetch_detection_history()

    return render_template('AdminHome.html', data=data1, history=history)


@app.route("/AdminHome")
def AdminHomeAlias():
    return Adminhomee()


@app.route("/DeleteUser/<userid>")
def DeleteUser(userid):
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
    cur = conn.cursor()
    cur.execute("DELETE FROM regtb WHERE id=%s", (userid,))
    conn.commit()
    conn.close()
    flash("User removed successfully")
    return redirect(url_for('AdminHomeAlias'))


@app.route("/Snapshot/<filename>")
def Snapshot(filename):
    if filename == "alert.jpg":
        return send_file("alert.jpg")
    return redirect(url_for('AdminHomeAlias'))



@app.route("/newuser", methods=['GET', 'POST'])
def newuser():
    if request.method == 'POST':
        name = request.form['uname']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        username = request.form['username']
        password = request.form['password']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
        cursor = conn.cursor()
        cursor.execute(
            "insert into regtb values('','" + name + "','" + mobile + "','" + email + "','" + address + "','" + username + "','" + password + "')")
        conn.commit()
        conn.close()
        flash("Record Saved!")
    return render_template('UserLogin.html')


@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        session['uname'] = request.form['username']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where username='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:

            flash('Username or Password is wrong')
            return render_template('UserLogin.html')
        else:

            session['mob'] = data[2]
            session['email'] = data[3]

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where username='" + username + "' and Password='" + password + "'")
            data1 = cur.fetchall()
            flash("LOGIN SUCCESSFULLY")



            history = fetch_detection_history(username, 8)
            return render_template('UserHome.html', data=data1, history=history)


@app.route("/Userhome")
def Userhome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + session['uname'] + "' ")
    data1 = cur.fetchall()
    history = fetch_detection_history(session['uname'], 8)
    return render_template('UserHome.html', data=data1, history=history)



@app.route("/Predict")
def Predict():
    Camera1()
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1accidentpredictiondb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + session['uname'] + "' ")
    data1 = cur.fetchall()
    history = fetch_detection_history(session['uname'], 8)
    return render_template('UserHome.html', data=data1, history=history)

def Camera1():
    import cv2
    from ultralytics import YOLO

    # Load the YOLOv8 model
    model = YOLO('runs/detect/Accident/weights/best.pt')
    # Open the video file
    # video_path = "path/to/your/video/file.mp4"
    cap = cv2.VideoCapture(0)
    dd1 = 0

    # Loop through the video frames
    while cap.isOpened():
        # Read a frame from the video
        success, frame = cap.read()

        if success:
            # Run YOLOv8 inference on the frame
            results = model(frame, conf=0.6)
            for result in results:
                if result.boxes:
                    box = result.boxes[0]
                    class_id = int(box.cls)
                    object_name = model.names[class_id]
                    print(object_name)

                    if object_name != '':
                        dd1 += 1

                    if dd1 == 100:
                        dd1 = 0
                        #import winsound
                        filename = 'alert.wav'
                        #winsound.PlaySound(filename, winsound.SND_FILENAME)

                        #annotated_frame = results[0].plot()

                        cv2.imwrite("alert.jpg", annotated_frame)
                        sendmail()
                        sendmsg(session['mob'], "Prediction Name:" + object_name)
                        confidence = str(round(float(box.conf[0]) * 100, 2)) + "%"
                        log_detection_event(session.get('uname', 'Unknown'), object_name, confidence, "Delivered", "Delivered", "alert.jpg")

            # Visualize the results on the frame
            annotated_frame = results[0].plot()

            # Display the annotated frame
            cv2.imshow("YOLO11 Inference", annotated_frame)

            # Break the loop if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    # Release the video capture object and close the display window
    cap.release()
    cv2.destroyAllWindows()




def sendmsg(targetno,message):
    import requests
    requests.post(
        "http://sms.creativepoint.in/api/push.json?apikey=YOUR_API_KEY&route=transsms&sender=FSSMSS&mobileno=" + targetno + "&text=Dear customer your msg is " + message + "  Sent By FSMSG FSSMSS")


def sendmail():
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders
    from datetime import datetime

    fromaddr = "projectmailm@gmail.com"
    toaddr = session['email']

    msg = MIMEMultipart('alternative')
    msg['From'] = fromaddr
    msg['To'] = toaddr
    msg['Subject'] = "⚠️ STADAERS Emergency Alert — Accident Detected"

    timestamp = datetime.now().strftime("%d %B %Y at %H:%M:%S")

    body_plain = f"""
STADAERS — Smart Traffic Accident Detection And Emergency Response System
─────────────────────────────────────────────────────────────────────────

ACCIDENT DETECTION ALERT

An accident event has been detected by the STADAERS AI monitoring system.

Detection Timestamp : {timestamp}
Monitoring Station  : {session.get('uname', 'Unknown')}
Alert Channels      : Email + SMS
Snapshot            : Attached to this email

─────────────────────────────────────────────────────────────────────────
RECOMMENDED ACTION

Please review the attached snapshot immediately and coordinate with
emergency response personnel if the incident requires intervention.

─────────────────────────────────────────────────────────────────────────
This is an automated alert generated by the STADAERS AI Detection Engine.
Do not reply to this email.
    """.strip()

    body_html = f"""
<!DOCTYPE html>
<html>
<body style="margin:0;padding:0;background:#f1f5f9;font-family:Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="padding:32px 16px;">
    <tr><td align="center">
      <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:8px;overflow:hidden;box-shadow:0 4px 16px rgba(0,0,0,0.08);">

        <!-- Header -->
        <tr>
          <td style="background:#0D47A1;padding:28px 32px;">
            <p style="margin:0;font-size:11px;font-weight:700;letter-spacing:0.1em;color:rgba(255,255,255,0.65);text-transform:uppercase;">Smart Traffic Accident Detection And Emergency Response</p>
            <h1 style="margin:6px 0 0;font-size:22px;color:#ffffff;">STADAERS</h1>
          </td>
        </tr>

        <!-- Alert Banner -->
        <tr>
          <td style="background:#DC2626;padding:14px 32px;">
            <p style="margin:0;font-size:13px;font-weight:700;color:#ffffff;letter-spacing:0.06em;text-transform:uppercase;">&#9888; Accident Detection Alert</p>
          </td>
        </tr>

        <!-- Body -->
        <tr>
          <td style="padding:32px;">
            <p style="margin:0 0 20px;font-size:15px;color:#1e293b;line-height:1.6;">
              The <strong>STADAERS AI Detection Engine</strong> has identified a potential accident event at your monitoring station.
            </p>

            <!-- Details Table -->
            <table width="100%" cellpadding="10" cellspacing="0" style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:6px;margin-bottom:24px;">
              <tr>
                <td style="font-size:12px;font-weight:700;color:#64748b;text-transform:uppercase;width:40%;border-bottom:1px solid #e2e8f0;">Detection Time</td>
                <td style="font-size:14px;color:#1e293b;border-bottom:1px solid #e2e8f0;">{timestamp}</td>
              </tr>
              <tr>
                <td style="font-size:12px;font-weight:700;color:#64748b;text-transform:uppercase;border-bottom:1px solid #e2e8f0;">Station / Operator</td>
                <td style="font-size:14px;color:#1e293b;border-bottom:1px solid #e2e8f0;">{session.get('uname', 'Unknown')}</td>
              </tr>
              <tr>
                <td style="font-size:12px;font-weight:700;color:#64748b;text-transform:uppercase;border-bottom:1px solid #e2e8f0;">Alert Channels</td>
                <td style="font-size:14px;color:#1e293b;border-bottom:1px solid #e2e8f0;">Email + SMS</td>
              </tr>
              <tr>
                <td style="font-size:12px;font-weight:700;color:#64748b;text-transform:uppercase;">Snapshot</td>
                <td style="font-size:14px;color:#1e293b;">Attached to this email</td>
              </tr>
            </table>

            <!-- Action Box -->
            <table width="100%" cellpadding="16" cellspacing="0" style="background:#fefce8;border:1px solid #fde68a;border-radius:6px;margin-bottom:24px;">
              <tr>
                <td>
                  <p style="margin:0;font-size:13px;font-weight:700;color:#92400e;">Recommended Action</p>
                  <p style="margin:6px 0 0;font-size:13px;color:#78350f;line-height:1.6;">
                    Review the attached snapshot immediately. If the incident requires intervention, please coordinate with emergency response personnel and relevant authorities without delay.
                  </p>
                </td>
              </tr>
            </table>

            <p style="margin:0;font-size:12px;color:#94a3b8;line-height:1.6;">
              This is an automated alert generated by the STADAERS AI Detection Engine. Do not reply to this email. All events are logged in your operator dashboard.
            </p>
          </td>
        </tr>

        <!-- Footer -->
        <tr>
          <td style="background:#f8fafc;border-top:1px solid #e2e8f0;padding:16px 32px;">
            <p style="margin:0;font-size:11px;color:#94a3b8;text-align:center;">
              STADAERS — Smart Traffic Accident Detection And Emergency Response System
            </p>
          </td>
        </tr>

      </table>
    </td></tr>
  </table>
</body>
</html>
    """.strip()

    msg.attach(MIMEText(body_plain, 'plain'))
    msg.attach(MIMEText(body_html, 'html'))

    # Attach snapshot — unchanged
    filename = "alert.jpg"
    attachment = open("alert.jpg", "rb")
    p = MIMEBase('application', 'octet-stream')
    p.set_payload((attachment).read())
    encoders.encode_base64(p)
    p.add_header('Content-Disposition', "attachment; filename= %s" % filename)
    msg.attach(p)

    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(fromaddr, "YOUR_APP_PASSWORD")
    text = msg.as_string()
    s.sendmail(fromaddr, toaddr, text)
    s.quit()

@app.route("/logout")
def logout():
    session.clear()
    flash("LOGGED OUT SUCCESSFULLY")
    return redirect(url_for('home'))


@app.route("/UserHistory")
def UserHistory():
    if 'uname' not in session:
        flash("Please log in first.")
        return redirect(url_for('UserLogin'))
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username=%s", (session['uname'],))
    data1 = cur.fetchall()
    cur.close()
    conn.close()
    history = fetch_detection_history(session['uname'], 100)
    return render_template('UserHistory.html', data=data1, history=history)


@app.route("/UserProfile")
def UserProfile():
    if 'uname' not in session:
        flash("Please log in first.")
        return redirect(url_for('UserLogin'))
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username=%s", (session['uname'],))
    data1 = cur.fetchall()
    cur.close()
    conn.close()
    history = fetch_detection_history(session['uname'], 100)
    return render_template('UserProfile.html', data=data1, history=history)


@app.route("/AdminUsers")
def AdminUsers():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb")
    data1 = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('AdminUsers.html', data=data1)


@app.route("/AdminLogs")
def AdminLogs():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb")
    data1 = cur.fetchall()
    cur.close()
    conn.close()
    history = fetch_detection_history(limit=100)
    emails_delivered = sum(1 for item in history if len(item) > 4 and item[4] == 'Delivered')
    snapshots_captured = sum(1 for item in history if len(item) > 6 and item[6])
    return render_template('AdminLogs.html', data=data1, history=history, 
                           emails_delivered=emails_delivered, snapshots_captured=snapshots_captured)


@app.route("/AdminProfile")
def AdminProfile():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb")
    data1 = cur.fetchall()
    cur.close()
    conn.close()
    history = fetch_detection_history(limit=100)
    return render_template('AdminProfile.html', data=data1, history=history)


@app.route("/AdminSnapshots")
def AdminSnapshots():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb")
    data1 = cur.fetchall()
    cur.close()
    conn.close()
    history = fetch_detection_history(limit=100)
    snapshots = [item for item in history if len(item) > 6 and item[6]]
    return render_template('AdminSnapshots.html', data=data1, history=history, snapshots=snapshots)


@app.route("/AdminMonitoring")
def AdminMonitoring():
    return render_template('AdminMonitoring.html')


if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)
