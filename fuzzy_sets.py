"""
Fuzzy sets for fever diagnosis system
Defines membership functions for temperature, headache, and fatigue
"""

import numpy as np

class FuzzySet:
    """Base class for fuzzy sets"""
    def __init__(self, name, min_val, max_val):
        self.name = name
        self.min_val = min_val
        self.max_val = max_val
    
    def membership(self, x):
        """Returns membership degree for input x"""
        raise NotImplementedError("Subclasses must implement this method")

class TriangularFuzzySet(FuzzySet):
    """Triangular fuzzy set"""
    def __init__(self, name, min_val, max_val, a, b, c):
        super().__init__(name, min_val, max_val)
        self.a = a  # Left vertex
        self.b = b  # Peak vertex
        self.c = c  # Right vertex
    
    def membership(self, x):
        if x <= self.a or x >= self.c:
            return 0.0
        elif self.a < x <= self.b:
            return (x - self.a) / (self.b - self.a)
        elif self.b < x < self.c:
            return (self.c - x) / (self.c - self.b)
        return 0.0

class TrapezoidalFuzzySet(FuzzySet):
    """Trapezoidal fuzzy set"""
    def __init__(self, name, min_val, max_val, a, b, c, d):
        super().__init__(name, min_val, max_val)
        self.a = a  # Left foot
        self.b = b  # Left shoulder
        self.c = c  # Right shoulder
        self.d = d  # Right foot
    
    def membership(self, x):
        if x <= self.a or x >= self.d:
            return 0.0
        elif self.a < x < self.b:
            return (x - self.a) / (self.b - self.a)
        elif self.b <= x <= self.c:
            return 1.0
        elif self.c < x < self.d:
            return (self.d - x) / (self.d - self.c)
        return 0.0

# Temperature fuzzy sets (in Celsius)
class TemperatureSets:
    def __init__(self):
        self.normal = TriangularFuzzySet("Normal", 35, 41, 35, 36.5, 37.5)
        self.mild = TriangularFuzzySet("Mild", 35, 41, 37.0, 38.0, 39.0)
        self.high = TriangularFuzzySet("High", 35, 41, 38.0, 40.0, 41.0)
    
    def get_membership(self, temp):
        """Get membership values for all temperature sets"""
        return {
            'Normal': self.normal.membership(temp),
            'Mild': self.mild.membership(temp),
            'High': self.high.membership(temp)
        }

# Headache intensity fuzzy sets (scale 0-10)
class HeadacheSets:
    def __init__(self):
        self.none = TriangularFuzzySet("None", 0, 10, 0, 0, 3)
        self.mild = TriangularFuzzySet("Mild", 0, 10, 1, 4, 7)
        self.severe = TriangularFuzzySet("Severe", 0, 10, 5, 8, 10)
    
    def get_membership(self, level):
        """Get membership values for all headache sets"""
        return {
            'None': self.none.membership(level),
            'Mild': self.mild.membership(level),
            'Severe': self.severe.membership(level)
        }

# Fatigue level fuzzy sets (scale 0-10)
class FatigueSets:
    def __init__(self):
        self.none = TriangularFuzzySet("None", 0, 10, 0, 0, 4)
        self.moderate = TriangularFuzzySet("Moderate", 0, 10, 2, 5, 8)
        self.severe = TriangularFuzzySet("Severe", 0, 10, 6, 9, 10)
    
    def get_membership(self, level):
        """Get membership values for all fatigue sets"""
        return {
            'None': self.none.membership(level),
            'Moderate': self.moderate.membership(level),
            'Severe': self.severe.membership(level)
        }

# Fever severity output fuzzy sets (scale 0-100)
class FeverSeveritySets:
    def __init__(self):
        self.normal = TrapezoidalFuzzySet("Normal", 0, 100, 0, 0, 20, 40)
        self.mild = TriangularFuzzySet("Mild", 0, 100, 30, 50, 70)
        self.high = TrapezoidalFuzzySet("High", 0, 100, 60, 80, 100, 100)
    
    def get_sets(self):
        """Return all fever severity sets"""
        return [self.normal, self.mild, self.high]