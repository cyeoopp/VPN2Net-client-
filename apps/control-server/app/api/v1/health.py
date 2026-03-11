from fastapi import APIRouter

from packages.shared.constants import STATUS_OK

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": STATUS_OK}
