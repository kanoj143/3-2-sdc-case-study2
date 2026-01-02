"""
Fuzzy rules for fever diagnosis
Implements rule base and inference mechanism
"""

class FuzzyRule:
    """Represents a single fuzzy rule"""
    def __init__(self, antecedents, consequent, weight=1.0):
        """
        antecedents: dict of {'variable': ('set_name', value)}
        consequent: tuple of ('variable', 'set_name')
        """
        self.antecedents = antecedents  # {'temp': ('Normal', degree), ...}
        self.consequent = consequent    # ('fever', 'Normal')
        self.weight = weight
    
    def evaluate(self, input_values):
        """Evaluate rule strength using minimum operator"""
        strengths = []
        
        for var_name, (set_name, _) in self.antecedents.items():
            if var_name in input_values:
                var_value = input_values[var_name]
                if set_name in var_value:
                    strengths.append(var_value[set_name])
                else:
                    return 0.0  # Set not found for this variable
            else:
                return 0.0  # Variable not in input
        
        if strengths:
            return min(strengths) * self.weight
        return 0.0

class RuleBase:
    """Collection of fuzzy rules for fever diagnosis"""
    def __init__(self):
        self.rules = []
        self._initialize_rules()
    
    def _initialize_rules(self):
        """Define the rule base for fever diagnosis"""
        
        # Rule 1: If temperature is Normal and headache is None and fatigue is None → Fever is Normal
        self.rules.append(FuzzyRule(
            antecedents={
                'temp': ('Normal', None),
                'headache': ('None', None),
                'fatigue': ('None', None)
            },
            consequent=('fever', 'Normal')
        ))
        
        # Rule 2: If temperature is Mild and headache is Mild → Fever is Mild
        self.rules.append(FuzzyRule(
            antecedents={
                'temp': ('Mild', None),
                'headache': ('Mild', None)
            },
            consequent=('fever', 'Mild')
        ))
        
        # Rule 3: If temperature is Mild and fatigue is Moderate → Fever is Mild
        self.rules.append(FuzzyRule(
            antecedents={
                'temp': ('Mild', None),
                'fatigue': ('Moderate', None)
            },
            consequent=('fever', 'Mild')
        ))
        
        # Rule 4: If temperature is High → Fever is High
        self.rules.append(FuzzyRule(
            antecedents={'temp': ('High', None)},
            consequent=('fever', 'High')
        ))
        
        # Rule 5: If temperature is Mild and headache is Severe and fatigue is Severe → Fever is High
        self.rules.append(FuzzyRule(
            antecedents={
                'temp': ('Mild', None),
                'headache': ('Severe', None),
                'fatigue': ('Severe', None)
            },
            consequent=('fever', 'High')
        ))
        
        # Rule 6: If temperature is Normal and headache is Severe → Fever is Mild
        self.rules.append(FuzzyRule(
            antecedents={
                'temp': ('Normal', None),
                'headache': ('Severe', None)
            },
            consequent=('fever', 'Mild')
        ))
        
        # Rule 7: If temperature is Normal and fatigue is Severe → Fever is Mild
        self.rules.append(FuzzyRule(
            antecedents={
                'temp': ('Normal', None),
                'fatigue': ('Severe', None)
            },
            consequent=('fever', 'Mild')
        ))
        
        # Rule 8: If headache is Severe and fatigue is Severe → Fever is Mild
        self.rules.append(FuzzyRule(
            antecedents={
                'headache': ('Severe', None),
                'fatigue': ('Severe', None)
            },
            consequent=('fever', 'Mild')
        ))
    
    def infer(self, fuzzified_inputs):
        """
        Perform fuzzy inference
        Returns: dict of {consequent_set: strength}
        """
        consequent_strengths = {}
        
        for rule in self.rules:
            strength = rule.evaluate(fuzzified_inputs)
            consequent_var, consequent_set = rule.consequent
            
            if consequent_set not in consequent_strengths:
                consequent_strengths[consequent_set] = strength
            else:
                # Use maximum operator for combining rules with same consequent
                consequent_strengths[consequent_set] = max(
                    consequent_strengths[consequent_set], strength
                )
        
        return consequent_strengths