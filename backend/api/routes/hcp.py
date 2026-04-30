
from fastapi import APIRouter,Depends
from models.interaction import Hcp
from core.db import get_session

router = APIRouter(prefix="/hcp", tags=["hcp"])

@router.get("/{hcp_id}")
async def get_hcp(hcp_id: int,session=Depends(get_session)):
    # Placeholder for fetching HCP details from the database
    hcp = session.query(Hcp).filter(Hcp.id == hcp_id).first()
    return hcp

@router.get('/')
async def list_hcps(session=Depends(get_session)):
    # Placeholder for listing all HCPs from the database
    hcps = session.query(Hcp).all()
    return hcps

@router.post('/')
async def create_hcp(hcp: Hcp, session=Depends(get_session)):
    # Placeholder for creating a new HCP in the database
    session.add(hcp)
    session.commit()
    session.refresh(hcp)
    return hcp