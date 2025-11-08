import requests
import logging
from typing import Dict, Optional
from datetime import datetime, timedelta
from src.config import Config
import json

logger = logging.getLogger(__name__)

class AnecdotesClient:
    def __init__(self, api_token: str):
        self.api_token = api_token
        self.jwt_token: Optional[str] = None
        self.jwt_expires_at: Optional[datetime] = None
        self.gateway_url = "https://gateway.anecdotes.ai"
        self.session = requests.Session()
    
    def _get_jwt(self) -> Optional[str]:
        if self.jwt_token and self.jwt_expires_at and datetime.now() < self.jwt_expires_at:
            logger.debug("Using cached JWT token")
            return self.jwt_token
        
        try:
            logger.info("Exchanging API token for JWT...")
            url = f"{self.gateway_url}/identity/v1/apikey/exchange"
            headers = {'x-anecdotes-api-key': self.api_token}
            
            response = self.session.get(url, headers=headers, timeout=Config.REQUEST_TIMEOUT)
            response.raise_for_status()
            
            self.jwt_token = response.text.strip()
            self.jwt_expires_at = datetime.now() + timedelta(minutes=55)
            logger.info("Successfully obtained JWT token")
            return self.jwt_token
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get JWT: {str(e)}")
            return None
    
    def push_evidence(self, evidence: Dict, evidence_type: str = None) -> Optional[str]:
        try:
            jwt = self._get_jwt()
            if not jwt:
                logger.error("Failed to obtain JWT token")
                return None
            
            endpoint = "/evidence/v1/evidence"
            url = f"{self.gateway_url}{endpoint}"
            
            headers = {
                'Authorization': f'Bearer {jwt}',
                'accept': 'application/json',
                'User-Agent': 'SoluDev-Custom-Plugin/1.0'
            }
            
            evidence_name = evidence.get('name', 'SoluDev Evidence')
            evidence_json = json.dumps(evidence)
            
            files = {
                'evidence_name': (None, evidence_name),
                'evidence_file': ('evidence.json', evidence_json, 'application/json'),
            }
            
            logger.info(f"Pushing evidence to Anecdotes: {evidence_name}")
            
            response = self.session.post(url, files=files, headers=headers, timeout=Config.REQUEST_TIMEOUT)
            logger.info(f"Response status: {response.status_code}")
            
            if response.status_code in [200, 201]:
                response_data = response.json()
                evidence_id_list = response_data.get('evidence_id', [])
                evidence_id = evidence_id_list[0] if isinstance(evidence_id_list, list) and evidence_id_list else None
                logger.info(f"✓ Successfully pushed evidence. ID: {evidence_id}")
                return evidence_id
            else:
                logger.error(f"Failed to push evidence. Status: {response.status_code}")
                logger.error(f"Response: {response.text[:500]}")
                return None
        except requests.exceptions.RequestException as e:
            logger.error(f"Error pushing evidence: {str(e)}")
            return None
    
    def test_connection(self) -> bool:
        try:
            logger.info("Testing Anecdotes connection...")
            jwt = self._get_jwt()
            if jwt:
                logger.info("✓ Successfully obtained JWT token - Anecdotes is reachable")
                return True
            else:
                logger.error("✗ Failed to obtain JWT token")
                return False
        except Exception as e:
            logger.error(f"Connection test failed: {str(e)}")
            return False
