from flask import (
    Flask,
    render_template,
    request,
    redirect
)
from config import Config

from services.validation_service import validate_ip
from services.ip_service import get_ip_details
from services.threat_service import get_threat_details

from models.database import (
    initialize_database,
    save_investigation,
    get_all_investigations,
    delete_investigation,
    get_dashboard_stats
)

from services.report_service import generate_pdf_report
from flask import send_file

from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.config.from_object(Config)

initialize_database()




@app.route("/", methods=["GET", "POST"])
def home():

    ip_address = None
    validation_result = None
    error_message = None

    ip_details = None
    threat_details = None

    if request.method == "POST":

        # Get IP entered by user
        ip_address = request.form.get("ip_address", "").strip()

        # Validate IP Address
        validation_result = validate_ip(ip_address)

        if validation_result["valid"]:

            # Fetch Geolocation Information
            ip_details = get_ip_details(ip_address)

            if ip_details["success"]:

                threat_details = get_threat_details(ip_address)

                if threat_details["success"]:

                    save_investigation(
                        ip=ip_details["ip"],
                        country=ip_details["country"],
                        city=ip_details["city"],
                        organization=ip_details["organization"],
                        threat_level=threat_details["threat_level"],
                        abuse_score=threat_details["score"]
                    )

                if not threat_details["success"]:
                    error_message = (
                        f"Threat Intelligence Error: "
                        f"{threat_details['message']}"
                    )

            else:
                error_message = (
                    f"Geolocation Error: "
                    f"{ip_details['message']}"
                )

        else:
            error_message = (
                "Please enter a valid IPv4 or IPv6 address."
            )

    return render_template(
        "index.html",
        ip_address=ip_address,
        validation_result=validation_result,
        error_message=error_message,
        ip_details=ip_details,
        threat_details=threat_details
    )

@app.route("/history")
def history():

    investigations = get_all_investigations()

    return render_template(
        "history.html",
        investigations=investigations
    )

@app.route("/delete/<int:record_id>")
def delete_record(record_id):

    delete_investigation(record_id)

    return redirect("/history")

@app.route("/report")
def download_report():

    ip = request.args.get("ip")

    ip_details = get_ip_details(ip)

    threat_details = get_threat_details(ip)

    filename = "investigation_report.pdf"

    generate_pdf_report(
        filename,
        ip_details,
        threat_details
    )

    return send_file(
        filename,
        as_attachment=True
    )

@app.route("/bulk", methods=["GET", "POST"])
def bulk_analysis():

    results = []

    if request.method == "POST":

        uploaded_file = request.files.get("ip_file")

        if uploaded_file and uploaded_file.filename:

            filename = secure_filename(uploaded_file.filename)

            file_contents = uploaded_file.read().decode("utf-8")

            ip_list = file_contents.splitlines()

            for ip in ip_list:

                ip = ip.strip()

                if not ip:
                    continue

                validation = validate_ip(ip)

                if not validation["valid"]:

                    results.append({
                        "ip": ip,
                        "status": "Invalid IP"
                    })

                    continue

                ip_details = get_ip_details(ip)

                threat_details = get_threat_details(ip)

                threat_level = "Unknown"
                score = 0

                if threat_details.get("success"):

                    threat_level = threat_details["threat_level"]
                    score = threat_details["score"]

                results.append({
                    "ip": ip,
                    "country": ip_details.get("country"),
                    "organization": ip_details.get("organization"),
                    "threat_level": threat_level,
                    "score": score,
                    "status": "Success"
                })

                save_investigation(
                    ip=ip,
                    country=ip_details.get("country"),
                    city=ip_details.get("city"),
                    organization=ip_details.get("organization"),
                    threat_level=threat_level,
                    abuse_score=score
                )

    return render_template(
        "bulk.html",
        results=results
    )

@app.route("/analytics")
def analytics():

    stats = get_dashboard_stats()

    return render_template(
        "analytics.html",
        stats=stats
    )

if __name__ == "__main__":
    app.run(debug=True)