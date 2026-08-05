import ipaddress


def validate_ip(ip):

    try:
        ip_obj = ipaddress.ip_address(ip)

        return {
            "valid": True,
            "version": ip_obj.version
        }

    except ValueError:

        return {
            "valid": False,
            "version": None
        }