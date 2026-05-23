from flask import Blueprint

health_bp = Blueprint("health", __name__)

@health_bp.route("/health", methods=["GET"])
def health_check():
    """
    Health check endpoint used by DevOps teams and load balancers.
    """
    return {
        "status": "ok",
        "service": "SmartTask API"
    }, 200
