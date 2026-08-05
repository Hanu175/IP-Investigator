import requests
import os
from dotenv import load_dotenv

load_dotenv()


def get_threat_details(ip):

    api_key = os.getenv("ABUSEIPDB_API_KEY")

    url = "https://api.abuseipdb.com/api/v2/check"

    headers = {
        "Accept": "application/json",
        "Key": api_key
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90,
        "verbose": ""
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        data = response.json()

        if response.status_code == 200:

            result = data["data"]

            score = result["abuseConfidenceScore"]

            if score <= 30:
                level = "LOW"

            elif score <= 60:
                level = "MEDIUM"

            else:
                level = "HIGH"

            return {
                "success": True,
                "score": score,
                "reports": result["totalReports"],
                "last_reported": result["lastReportedAt"],
                "country_code": result["countryCode"],
                "usage_type": result["usageType"],
                "domain": result["domain"],
                "threat_level": level
            }

        return {
            "success": False,
            "message": data.get(
                "errors",
                [{"detail": "Unknown error"}]
            )[0]["detail"]
        }

    except requests.RequestException as e:

        return {
            "success": False,
            "message": str(e)
        }