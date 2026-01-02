"""
Main fuzzy logic system for fever diagnosis
"""

from fuzzy_sets import TemperatureSets, HeadacheSets, FatigueSets, FeverSeveritySets
from rules import RuleBase
from defuzzifier import CentroidDefuzzifier

class FeverDiagnosisSystem:
    """Fuzzy logic system for fever diagnosis"""
    
    def __init__(self):
        self.temp_sets = TemperatureSets()
        self.headache_sets = HeadacheSets()
        self.fatigue_sets = FatigueSets()
        self.fever_sets = FeverSeveritySets()
        self.rule_base = RuleBase()
        self.defuzzifier = CentroidDefuzzifier()
    
    def fuzzify_inputs(self, temperature, headache, fatigue):
        """Convert crisp inputs to fuzzy membership values"""
        return {
            'temp': self.temp_sets.get_membership(temperature),
            'headache': self.headache_sets.get_membership(headache),
            'fatigue': self.fatigue_sets.get_membership(fatigue)
        }
    
    def diagnose(self, temperature, headache, fatigue):
        """
        Main diagnosis function
        Returns: (severity_score, severity_category, details)
        """
        # Step 1: Fuzzify inputs
        fuzzified = self.fuzzify_inputs(temperature, headache, fatigue)
        
        # Step 2: Apply fuzzy rules
        rule_strengths = self.rule_base.infer(fuzzified)
        
        # Step 3: Defuzzify to get crisp output
        severity_score = self.defuzzifier.defuzzify(
            self.fever_sets.get_sets(),
            rule_strengths
        )
        
        # Step 4: Determine severity category
        severity_category = self._categorize_severity(severity_score)
        
        # Prepare detailed results
        details = {
            'fuzzified_inputs': fuzzified,
            'rule_strengths': rule_strengths,
            'severity_score': severity_score,
            'severity_category': severity_category
        }
        
        return severity_score, severity_category, details
    
    def _categorize_severity(self, score):
        """Convert numerical score to category"""
        if score < 30:
            return "Normal"
        elif score < 60:
            return "Mild"
        else:
            return "High"
    
    def get_membership_plots(self):
        """Get data for plotting membership functions (for visualization)"""
        import numpy as np
        
        # Temperature plot data
        temp_range = np.linspace(35, 41, 100)
        temp_data = {
            'Normal': [self.temp_sets.normal.membership(x) for x in temp_range],
            'Mild': [self.temp_sets.mild.membership(x) for x in temp_range],
            'High': [self.temp_sets.high.membership(x) for x in temp_range],
            'x': temp_range
        }
        
        # Headache plot data
        headache_range = np.linspace(0, 10, 100)
        headache_data = {
            'None': [self.headache_sets.none.membership(x) for x in headache_range],
            'Mild': [self.headache_sets.mild.membership(x) for x in headache_range],
            'Severe': [self.headache_sets.severe.membership(x) for x in headache_range],
            'x': headache_range
        }
        
        # Fatigue plot data
        fatigue_range = np.linspace(0, 10, 100)
        fatigue_data = {
            'None': [self.fatigue_sets.none.membership(x) for x in fatigue_range],
            'Moderate': [self.fatigue_sets.moderate.membership(x) for x in fatigue_range],
            'Severe': [self.fatigue_sets.severe.membership(x) for x in fatigue_range],
            'x': fatigue_range
        }
        
        # Fever severity plot data
        fever_range = np.linspace(0, 100, 100)
        fever_data = {
            'Normal': [self.fever_sets.normal.membership(x) for x in fever_range],
            'Mild': [self.fever_sets.mild.membership(x) for x in fever_range],
            'High': [self.fever_sets.high.membership(x) for x in fever_range],
            'x': fever_range
        }
        
        return {
            'temperature': temp_data,
            'headache': headache_data,
            'fatigue': fatigue_data,
            'fever_severity': fever_data
        }