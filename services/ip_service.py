import requests


def get_ip_details(ip):

    url = f"https://ipapi.co/{ip}/json/"

    try:
        response = requests.get(url, timeout=10)

        data = response.json()

        if "error" not in data:

            return {
                "success": True,
                "ip": data.get("ip"),
                "network": data.get("network"),
                "version": data.get("version"),
                "city": data.get("city"),
                "region": data.get("region"),
                "country": data.get("country_name"),
                "country_code": data.get("country"),
                "postal": data.get("postal"),
                "latitude": data.get("latitude"),
                "longitude": data.get("longitude"),
                "timezone": data.get("timezone"),
                "asn": data.get("asn"),
                "organization": data.get("org")
            }

        return {
            "success": False,
            "message": data.get(
                "reason",
                "Unable to retrieve IP data."
            )
        }

    except requests.RequestException as e:

        return {
            "success": False,
            "message": f"Connection Error: {str(e)}"
        }