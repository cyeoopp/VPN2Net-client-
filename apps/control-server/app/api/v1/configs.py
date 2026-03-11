from fastapi import APIRouter

from app.services.config_service import generate_config
from packages.shared.models import GenerateConfigResponse

router = APIRouter()


@router.post("/devices/{device_id}/generate-config", response_model=GenerateConfigResponse)
def generate(device_id: str) -> GenerateConfigResponse:
    return generate_config(device_id)
