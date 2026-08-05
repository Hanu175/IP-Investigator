from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(
    filename,
    ip_details,
    threat_details
):

    document = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "<b>IP Intelligence Dashboard</b>",
            styles["Title"]
        )
    )

    content.append(
        Paragraph(
            "Investigation Report",
            styles["Heading2"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"IP Address: {ip_details['ip']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Country: {ip_details['country']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"City: {ip_details['city']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Organization: {ip_details['organization']}",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "<b>Threat Intelligence</b>",
            styles["Heading3"]
        )
    )

    content.append(
        Paragraph(
            f"Threat Level: {threat_details['threat_level']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Abuse Confidence Score: "
            f"{threat_details['score']}%",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Total Reports: "
            f"{threat_details['reports']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Domain: "
            f"{threat_details['domain']}",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 20))

    recommendation = (
        "No immediate threat detected."
        if threat_details["score"] <= 30
        else
        "Further investigation recommended."
    )

    content.append(
        Paragraph(
            f"Recommendation: {recommendation}",
            styles["BodyText"]
        )
    )

    document.build(content)