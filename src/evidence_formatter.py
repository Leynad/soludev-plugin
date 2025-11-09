import logging
import json
from typing import List, Dict

logger = logging.getLogger(__name__)

class EvidenceFormatter:
    @staticmethod
    def format_users_evidence(users: List[Dict]) -> Dict:
        try:
            logger.info(f"DEBUG: Received users type: {type(users)}, length: {len(users) if isinstance(users, list) else 'N/A'}")
            logger.info(f"DEBUG: First user data: {json.dumps(users[0] if users else {}, default=str)}")
            
            rows = []
            for user in users:
                logger.info(f"DEBUG: Processing user: {user}")
                name = f"{user.get('first_name', '')} {user.get('last_name', '')}".strip()
                rows.append({
                    'id': str(user.get('user_id', '')),
                    'name': name,
                    'email': str(user.get('email', '')),
                    'role': str(user.get('assigned_role', ''))
                })
            
            evidence = {
                'name': 'SoluDev Users',
                'description': 'Active users in SoluDev system',
                'tables': [{
                    'name': 'Users',
                    'description': f'List of {len(rows)} users',
                    'columns': [
                        {'name': 'User ID', 'type': 'string'},
                        {'name': 'Name', 'type': 'string'},
                        {'name': 'Email', 'type': 'string'},
                        {'name': 'Assigned Role', 'type': 'string'}
                    ],
                    'rows': rows
                }]
            }
            
            logger.info(f"Formatted {len(rows)} users. Sample row: {rows[0] if rows else 'empty'}")
            return evidence
        except Exception as e:
            logger.error(f"Error formatting users: {str(e)}", exc_info=True)
            return {}
    
    @staticmethod
    def format_roles_evidence(roles: List[Dict]) -> Dict:
        try:
            logger.info(f"DEBUG: Received roles type: {type(roles)}, length: {len(roles) if isinstance(roles, list) else 'N/A'}")
            logger.info(f"DEBUG: First role data: {json.dumps(roles[0] if roles else {}, default=str)}")
            
            rows = []
            for role in roles:
                logger.info(f"DEBUG: Processing role: {role}")
                permissions_str = ', '.join(str(p) for p in role.get('permissions', []))
                rows.append({
                    'id': str(role.get('role_id', '')),
                    'name': str(role.get('role_name', '')),
                    'permissions': permissions_str,
                    'description': str(role.get('description', ''))
                })
            
            evidence = {
                'name': 'SoluDev Roles',
                'description': 'Roles and permissions in SoluDev system',
                'tables': [{
                    'name': 'Roles and Permissions',
                    'description': f'List of {len(rows)} roles',
                    'columns': [
                        {'name': 'Role ID', 'type': 'string'},
                        {'name': 'Role Name', 'type': 'string'},
                        {'name': 'Permissions', 'type': 'string'},
                        {'name': 'Description', 'type': 'string'}
                    ],
                    'rows': rows
                }]
            }
            
            logger.info(f"Formatted {len(rows)} roles. Sample row: {rows[0] if rows else 'empty'}")
            return evidence
        except Exception as e:
            logger.error(f"Error formatting roles: {str(e)}", exc_info=True)
            return {}
