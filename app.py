from flask import Flask, render_template, request
from config import Config

from services.validation_service import validate_ip
from services.ip_service import get_ip_details

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/", methods=["GET", "POST"])
def home():

    ip_address = None
    validation_result = None
    error_message = None
    ip_details = None

    if request.method == "POST":

        ip_address = request.form.get("ip_address").strip()

        validation_result = validate_ip(ip_address)

        if validation_result["valid"]:

            ip_details = get_ip_details(ip_address)

            if not ip_details["success"]:
                error_message = ip_details["message"]

        else:
            error_message = "Please enter a valid IPv4 or IPv6 address."

    return render_template(
        "index.html",
        ip_address=ip_address,
        validation_result=validation_result,
        error_message=error_message,
        ip_details=ip_details
    )


if __name__ == "__main__":
    app.run(debug=True)