from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import csv
import cv2

from backend.ai_parser import extract_invoice_ai
from backend.database import init_db, save_invoice, get_invoices
from backend.ocr_reader import extract_text_with_boxes
from backend.event_logger import log_event

app = FastAPI()

# initialize database
init_db()

# enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "data"
FRONTEND_FOLDER = "frontend"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ---------- FRONTEND ROUTES ----------

@app.get("/")
def home():
    return FileResponse(os.path.join(FRONTEND_FOLDER, "home.html"))


@app.get("/upload")
def upload_page():
    return FileResponse(os.path.join(FRONTEND_FOLDER, "index.html"))


@app.get("/dashboard")
def dashboard_page():
    return FileResponse(os.path.join(FRONTEND_FOLDER, "dashboard.html"))


# ---------- UPLOAD INVOICE ----------

@app.post("/upload-invoice")
async def upload_invoice(file: UploadFile = File(...)):

    log_event("InvoiceUploaded")

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    # save uploaded file
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    log_event("OCRStarted")

    # OCR with word boxes
    image, words, extracted_text = extract_text_with_boxes(file_path)

    print("\n===== OCR TEXT OUTPUT =====")
    print(extracted_text)
    print("===========================\n")

    log_event("OCRCompleted")

    # draw bounding boxes around important words
    for word in words:

        if word["text"].lower() in ["vendor", "invoice", "date", "amount", "total"]:

            x, y, w, h = word["box"]

            cv2.rectangle(
                image,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

    annotated_path = os.path.join(UPLOAD_FOLDER, "annotated_invoice.png")

    cv2.imwrite(annotated_path, image)

    log_event("BoundingBoxesDrawn")

    # AI extraction
    invoice_data = extract_invoice_ai(extracted_text)

    log_event("InvoiceParsed")

    # save to database
    invoice_id = save_invoice(invoice_data)

    log_event("InvoiceStored")

    return {
        "invoice_id": invoice_id,
        "invoice": invoice_data,
        "annotated_image": annotated_path
    }


# ---------- LIST INVOICES ----------

@app.get("/invoices")
def list_invoices():
    invoices = get_invoices()
    return invoices


# ---------- EXPORT CSV ----------

@app.get("/export-csv")
def export_csv():

    invoices = get_invoices()

    csv_file = os.path.join(UPLOAD_FOLDER, "invoices.csv")

    with open(csv_file, "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(
            ["ID", "Vendor", "Invoice Number", "Date", "Amount"]
        )

        for row in invoices:
            writer.writerow(row)

    return FileResponse(csv_file)