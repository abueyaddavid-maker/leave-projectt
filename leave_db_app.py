@app.api_route("/result", methods=["GET", "POST"], response_class=HTMLResponse)
def result(request: Request, service: str = Form(None), nid: str = Form(None)):
    # اجلب القيم من الفورم إن وُجدت، وإلا من الاستعلام في الرابط (?nid=...&service=...)
    if not service or not nid:
        qp = request.query_params
        service = service or qp.get("service")
        nid = nid or qp.get("nid")

    if not service or not nid:
        return "<h3>⚠️ يرجى إدخال رقم الهوية ورمز الخدمة</h3><a href='/'>رجوع</a>"

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        SELECT name, issued, start_date, end_date, days, doctor, title
        FROM leaves WHERE nid=? AND service=?
    """, (nid.strip(), service.strip()))
    row = cur.fetchone()
    conn.close()

    if not row:
        return "<h3>⚠️ لا توجد إجازة مسجلة بهذه البيانات</h3><a href='/'>رجوع</a>"

    name, issued, start_date, end_date, days, doctor, title = row
    return f"""
    <html dir="rtl">
      <head><meta charset="utf-8"><title>نتيجة الاستعلام</title></head>
      <body>
        <h2>نتيجة الاستعلام</h2>
        <p><b>الاسم:</b> {name}</p>
        <p><b>