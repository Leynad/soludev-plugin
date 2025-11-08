import requests
import logging
from typing import List, Dict, Optional
from src.config import Config

logger = logging.getLogger(__name__)

class SoluDevClient:
    def __init__(self, base_url: str, username: str, api_key: str):
        self.base_url = base_url
        self.username = username
        self.api_key = api_key
        self.access_token = None
        self.session = requests.Session()
    
    def authenticate(self) -> bool:
        try:
            url = f"{self.base_url}/login"
            payload = {
                'username': self.username,
                'api_key': self.api_key
            }
            
            logger.info(f"Authenticating with SoluDev at {url}")
            response = self.session.post(url, json=payload, timeout=Config.REQUEST_TIMEOUT)
            response.raise_for_status()
            
            data = response.json()
            self.access_token = data.get('access_token')
            logger.debug(f"Login response: {data}")
            logger.info("Successfully authenticated with SoluDev. Token expires in 3600 seconds")
            return True
        except requests.exceptions.RequestException as e:
            logger.error(f"Authentication failed: {str(e)}")
            return False
    
    def get_users(self) -> Optional[List[Dict]]:
        try:
            if not self.access_token:
                if not self.authenticate():
                    return None
            
            url = f"{self.base_url}/users"
            headers = {'Authorization': f'Bearer {self.access_token}'}
            
            logger.info("Fetching users from SoluDev...")
            response = self.session.get(url, headers=headers, timeout=Config.REQUEST_TIMEOUT)
            response.raise_for_status()
            
            users = response.json()
            logger.info(f"Successfully fetched {len(users)} users")
            return users
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch users: {str(e)}")
            return None
    
    def get_roles(self) -> Optional[List[Dict]]:
        try:
            if not self.access_token:
                if not self.authenticate():
                    return None
            
            url = f"{self.base_url}/roles"
            headers = {'Authorization': f'Bearer {self.access_token}'}
            
            logger.info("Fetching roles from SoluDev...")
            response = self.session.get(url, headers=headers, timeout=Config.REQUEST_TIMEOUT)
            response.raise_for_status()
            
            roles = response.json()
            logger.info(f"Successfully fetched {len(roles)} roles")
            return roles
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch roles: {str(e)}")
            return None
