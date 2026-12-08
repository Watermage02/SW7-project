from flask_jwt_extended import get_jwt, get_jwt_identity

def get_service_name():
    claims = get_jwt()
    return claims.get("service_client") or get_jwt_identity() or ""


def is_ad():
    return "AD" in get_service_name()


def is_backend():
    return get_service_name() == "Backend"