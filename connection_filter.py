"""
Filter connections to find engineering managers
"""

import re

class ConnectionFilter:
    def __init__(self):
        # Keywords that indicate engineering management roles
        self.manager_keywords = [
            'engineering manager',
            'software engineering manager',
            'senior engineering manager',
            'principal engineering manager',
            'director of engineering',
            'vp of engineering',
            'vice president of engineering',
            'head of engineering',
            'engineering lead',
            'technical lead',
            'team lead',
            'development manager',
            'software development manager',
            'technical manager',
            'engineering director',
            'cto',
            'chief technology officer',
            'vp engineering',
            'director engineering'
        ]
        
        # Additional keywords that might indicate management
        self.secondary_keywords = [
            'manager',
            'lead',
            'director',
            'head of',
            'vp',
            'vice president'
        ]
        
        # Engineering-related keywords
        self.engineering_keywords = [
            'engineering',
            'software',
            'development',
            'technical',
            'technology',
            'platform',
            'infrastructure',
            'backend',
            'frontend',
            'full stack',
            'devops',
            'mobile',
            'web'
        ]
    
    def filter_engineering_managers(self, connections):
        """Filter connections to find engineering managers"""
        engineering_managers = []
        
        for connection in connections:
            if self.is_engineering_manager(connection):
                engineering_managers.append(connection)
        
        return engineering_managers
    
    def is_engineering_manager(self, connection):
        """Check if a connection is likely an engineering manager"""
        title = connection.get('title', '').lower()
        
        # Direct match with manager keywords
        for keyword in self.manager_keywords:
            if keyword in title:
                return True
        
        # Check for combination of management + engineering keywords
        has_management = any(keyword in title for keyword in self.secondary_keywords)
        has_engineering = any(keyword in title for keyword in self.engineering_keywords)
        
        return has_management and has_engineering
    
    def get_manager_score(self, connection):
        """Get a score indicating how likely someone is to be an engineering manager"""
        title = connection.get('title', '').lower()
        score = 0
        
        # Direct matches get highest score
        for keyword in self.manager_keywords:
            if keyword in title:
                score += 10
        
        # Management keywords
        for keyword in self.secondary_keywords:
            if keyword in title:
                score += 3
        
        # Engineering keywords
        for keyword in self.engineering_keywords:
            if keyword in title:
                score += 2
        
        return score
    
    def filter_by_score(self, connections, min_score=5):
        """Filter connections by manager score threshold"""
        filtered = []
        
        for connection in connections:
            score = self.get_manager_score(connection)
            if score >= min_score:
                connection['manager_score'] = score
                filtered.append(connection)
        
        # Sort by score (highest first)
        return sorted(filtered, key=lambda x: x['manager_score'], reverse=True)