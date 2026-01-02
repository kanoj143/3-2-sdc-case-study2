"""
Defuzzification methods to convert fuzzy output to crisp value
"""

import numpy as np

class Defuzzifier:
    """Base class for defuzzification methods"""
    @staticmethod
    def defuzzify(fuzzy_sets, strengths):
        """Convert fuzzy output to crisp value"""
        raise NotImplementedError("Subclasses must implement this method")

class CentroidDefuzzifier(Defuzzifier):
    """Centroid (center of gravity) defuzzification method"""
    
    @staticmethod
    def defuzzify(fuzzy_sets, strengths):
        """
        fuzzy_sets: list of output fuzzy sets
        strengths: dict of {set_name: strength}
        
        Returns: crisp output value
        """
        # Create a fine-grained universe of discourse
        min_val = min([fs.min_val for fs in fuzzy_sets])
        max_val = max([fs.max_val for fs in fuzzy_sets])
        step = (max_val - min_val) / 1000
        
        x_values = np.arange(min_val, max_val + step, step)
        
        numerator = 0
        denominator = 0
        
        for x in x_values:
            # Find maximum membership at this x across all sets (clipped by rule strength)
            membership = 0
            for fs in fuzzy_sets:
                set_name = fs.name
                if set_name in strengths:
                    membership = max(membership, min(fs.membership(x), strengths[set_name]))
            
            numerator += x * membership
            denominator += membership
        
        if denominator == 0:
            return (min_val + max_val) / 2  # Return midpoint if no membership
        
        return numerator / denominator

class MeanOfMaximaDefuzzifier(Defuzzifier):
    """Mean of Maxima defuzzification method"""
    
    @staticmethod
    def defuzzify(fuzzy_sets, strengths):
        """
        fuzzy_sets: list of output fuzzy sets
        strengths: dict of {set_name: strength}
        
        Returns: crisp output value
        """
        # Create a fine-grained universe of discourse
        min_val = min([fs.min_val for fs in fuzzy_sets])
        max_val = max([fs.max_val for fs in fuzzy_sets])
        step = (max_val - min_val) / 1000
        
        x_values = np.arange(min_val, max_val + step, step)
        
        # Find maximum membership value
        max_membership = 0
        max_points = []
        
        for x in x_values:
            membership = 0
            for fs in fuzzy_sets:
                set_name = fs.name
                if set_name in strengths:
                    membership = max(membership, min(fs.membership(x), strengths[set_name]))
            
            if membership > max_membership:
                max_membership = membership
                max_points = [x]
            elif membership == max_membership and max_membership > 0:
                max_points.append(x)
        
        if not max_points:
            return (min_val + max_val) / 2
        
        return sum(max_points) / len(max_points)