import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class EvidenceFormatter:
    @staticmethod
    def format_users_evidence(users: List[Dict]) -> Dict:
        try:
            formatted_users = []
            for user in users:
                formatted_users.append({
                    'id': user.get('id'),
                    'username': user.get('username'),
                    'email': user.get('email'),
                    'status': user.get('status', 'active')
                })
            
            evidence = {
                'name': 'SoluDev Users and Roles',
                'type': 'users_and_roles',
                'data': {
                    'users': formatted_users,
                    'total_users': len(formatted_users)
                }
            }
            
            logger.info(f"Formatted {len(formatted_users)} users into evidence format")
            return evidence
        except Exception as e:
            logger.error(f"Error formatting users evidence: {str(e)}")
            return {}
    
    @staticmethod
    def format_roles_evidence(roles: List[Dict]) -> Dict:
        try:
            formatted_roles = []
            for role in roles:
                formatted_roles.append({
                    'id': role.get('id'),
                    'name': role.get('name'),
                    'permissions': role.get('permissions', []),
                    'description': role.get('description', '')
                })
            
            evidence = {
                'name': 'SoluDev Roles and Permissions',
                'type': 'roles_and_permissions',
                'data': {
                    'roles': formatted_roles,
                    'total_roles': len(formatted_roles)
                }
            }
            
            logger.info(f"Formatted {len(formatted_roles)} roles into evidence format")
            return evidence
        except Exception as e:
            logger.error(f"Error formatting roles evidence: {str(e)}")
            return {}
