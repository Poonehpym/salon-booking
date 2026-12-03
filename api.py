from fastapi import FastAPI
import sqlite3
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Salon API is working!"}
@app.get("/bookings")
def get_bookings():
    conn = sqlite3.connect("salon.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name, service, time FROM bookings")
    rows = cur.fetchall()
    conn.close()
    return rows
class Booking(BaseModel):
    name: str
    phone: str
    service: str
    time: str

@app.post("/book")
def book(b: Booking):
    if not (b.phone.isdigit() and len(b.phone) == 11 and b.phone.startswith("09")):
        return {"ok": False, "message": "شماره موبایل درست نیست"}

    hour = int(b.time.split(":")[0])
    if hour < 9 or hour >= 20:
        return {"ok": False, "message": "آرایشگاه ساعت ۹ تا ۲۰ باز است"}

    conn = sqlite3.connect("salon.db")
    cur = conn.cursor()
    cur.execute("SELECT id FROM bookings WHERE time = ?", (b.time,))
    if cur.fetchone():
        conn.close()
        return {"ok": False, "message": "این ساعت پر است"}
    cur.execute(
        "INSERT INTO bookings (name, phone, service, time) VALUES (?, ?, ?, ?)",
        (b.name, b.phone, b.service, b.time),
    )
    conn.commit()
    conn.close()
    return {"ok": True, "message": "نوبت شما ثبت شد ✅"}