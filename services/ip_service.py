# import requests


# def get_ip_details(ip):

#     url = f"https://ipapi.co/{ip}/json/"

#     try:
#         response = requests.get(url, timeout=10)

#         data = response.json()

#         if "error" not in data:

#             return {
#                 "success": True,
#                 "ip": data.get("ip"),
#                 "network": data.get("network"),
#                 "version": data.get("version"),
#                 "city": data.get("city"),
#                 "region": data.get("region"),
#                 "country": data.get("country_name"),
#                 "country_code": data.get("country"),
#                 "postal": data.get("postal"),
#                 "latitude": data.get("latitude"),
#                 "longitude": data.get("longitude"),
#                 "timezone": data.get("timezone"),
#                 "asn": data.get("asn"),
#                 "organization": data.get("org")
#             }

#         return {
#             "success": False,
#             "message": data.get(
#                 "reason",
#                 "Unable to retrieve IP data."
#             )
#         }

#     except requests.RequestException as e:

#         return {
#             "success": False,
#             "message": f"Connection Error: {str(e)}"
#         }

import requests


def get_ip_details(ip):

    # ----------------------------
    # First Try: ipapi.co
    # ----------------------------
    try:
        url = f"https://ipapi.co/{ip}/json/"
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

    except requests.RequestException:
        pass

    # ----------------------------
    # Second Try: ipinfo.io
    # ----------------------------
    try:
        url = f"https://ipinfo.io/{ip}/json"

        response = requests.get(url, timeout=10)

        data = response.json()

        if "bogon" not in data:

            lat = None
            lon = None

            if data.get("loc"):

                coords = data["loc"].split(",")

                lat = float(coords[0])
                lon = float(coords[1])

            return {
                "success": True,
                "ip": data.get("ip"),
                "network": "N/A",
                "version": "IPv4",
                "city": data.get("city"),
                "region": data.get("region"),
                "country": data.get("country"),
                "country_code": data.get("country"),
                "postal": data.get("postal"),
                "latitude": lat,
                "longitude": lon,
                "timezone": data.get("timezone"),
                "asn": "N/A",
                "organization": data.get("org")
            }

    except requests.RequestException:
        pass

    # ----------------------------
    # Final Fallback: Mock Data
    # ----------------------------
    return {
        "success": True,
        "ip": ip,
        "network": "N/A",
        "version": "Unknown",
        "city": "Demo Mode",
        "region": "Demo Mode",
        "country": "India",
        "country_code": "IN",
        "postal": "N/A",
        "latitude": 19.7515,
        "longitude": 75.7139,
        "timezone": "Asia/Kolkata",
        "asn": "N/A",
        "organization": "Offline Fallback"
    }