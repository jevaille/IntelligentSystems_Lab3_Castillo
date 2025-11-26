class RuleBasedSystem:
    def __init__(self):
        self.facts = set()
        self.rules = []
        
    def add_rule(self, antecedent, consequent):
        self.rules.append((antecedent, consequent))
    
    def add_fact(self, fact):
        self.facts.add(fact)

    def evaluate(self, antecedent):
        if isinstance(antecedent, str):
            return antecedent in self.facts
        
        if isinstance(antecedent, list):
            return all(self.evaluate(a) for a in antecedent)
        
        if isinstance(antecedent, tuple):
            op = antecedent[0].lower()
            if op == "and":
                return all(self.evaluate(a) for a in antecedent[1:])
            elif op == "or":
                return any(self.evaluate(a) for a in antecedent[1:])
            elif op == "not":
                return not self.evaluate(antecedent[1])
        
        return False

    def forward_chain(self):
        new_fact_found = True
        
        while new_fact_found:
            new_fact_found = False
            for antecedent, consequent in self.rules:
                if self.evaluate(antecedent) and consequent not in self.facts:
                    self.facts.add(consequent)
                    print(f"Inferred new fact: {consequent}")
        
        print("\nInference complete. Final facts:")
        for fact in sorted(self.facts):
            print(" -", fact)


if __name__ == "__main__":
    system = RuleBasedSystem()
    
    # rules
    system.add_rule("has_fur", "is_mammal")
    system.add_rule("has_feathers", "is_bird")
    system.add_rule(("and", "is_mammal", "eats_meat"), "is_carnivore")
    system.add_rule(("and", "is_mammal", "has_hooves"), "is_ungulate")
    system.add_rule(("and", "is_carnivore", "has_tawny_color", "has_dark_spots"), "is_cheetah")
    system.add_rule(("and", "is_ungulate", "has_long_neck", "has_long_legs"), "is_giraffe")
    system.add_rule(("and", "is_carnivore", "has_tawny_color", "has_black_stripes"), "is_tiger")
    system.add_rule(("and", "is_ungulate", "has_black_stripes"), "is_zebra")
    system.add_rule("is_bird", "is_animal")
    system.add_rule("is_mammal", "is_animal")
    
    # initial facts
    system.add_fact("has_fur")
    system.add_fact("eats_meat")
    system.add_fact("has_tawny_color")
    system.add_fact("has_black_stripes")
    
    system.forward_chain()
