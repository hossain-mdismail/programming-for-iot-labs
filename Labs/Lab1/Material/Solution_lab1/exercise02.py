class ConditionRule:

    def __init__(self, threshold):
        self.threshold = threshold

    def set_threshold(self, threshold):
        self.threshold = threshold

    def evaluate(self, value):
        return value > self.threshold


class TemperatureRule(ConditionRule):

    def evaluate(self, temperature):
        return temperature > self.threshold


class LightRule(ConditionRule):

    def evaluate(self, light):
        return light > self.threshold


class RuleController:

    def __init__(self):
        self.rules = {}

    def add(self, name, rule):
        if not isinstance(rule, ConditionRule):
            raise TypeError("Rule must inherit from ConditionRule.")
        self.rules[name] = rule
        print(f"Rule '{name}' added.")

    def update(self, name, threshold):
        if name in self.rules:
            self.rules[name].set_threshold(threshold)
            print("Rule updated.")
        else:
            print("Rule not found.")

    def delete(self, name):
        if name in self.rules:
            del self.rules[name]
            print("Rule deleted.")
        else:
            print("Rule not found.")

    def evaluate(self, temperature, light):
        if not self.rules:
            print("No rules configured.") 
            return

        for name, rule in self.rules.items():
            if isinstance(rule, TemperatureRule):  # checks if the rule is an instance of TemparatureRule class or not
                result = rule.evaluate(temperature)
                print(name, ":", result)
            elif isinstance(rule, LightRule):
                result = rule.evaluate(light)
                print(name, ":", result)

    def rulesList(self):
        if not self.rules:
            print("No rules configured.")
            return

        for name, rule in self.rules.items():
            if isinstance(rule, TemperatureRule):
                print(name, "- Temperature - threshold:", rule.threshold)
            elif isinstance(rule, LightRule):
                print(name, "- Light - threshold:", rule.threshold)


if __name__ == "__main__":
    controller = RuleController()

    while True:
        command = input(
            "\nEnter command (add/update/delete/evaluate/rules/exit): "
        ).strip().lower()

        if command == "add": # can add rule type and rule
            ruleType = input("Enter rule type (temperature/light): ").strip().lower()
            name = input("Enter rule name: ").strip()

            try:
                threshold = float(input("Enter threshold: "))
            except ValueError:
                print("Invalid threshold. Must be a number.")
                continue

            if ruleType == "temperature":
                controller.add(name, TemperatureRule(threshold))
            elif ruleType == "light":
                controller.add(name, LightRule(threshold))
            else:
                print("Invalid rule type.")

        elif command == "update":
            name = input("Enter rule name: ").strip() # can update rules
            try:
                threshold = float(input("Enter new threshold: "))
            except ValueError:
                print("Invalid threshold. Must be a number.")
                continue
            controller.update(name, threshold)

        elif command == "delete":
            name = input("Enter rule name: ").strip() # we can delete  rules
            controller.delete(name)

        elif command == "evaluate":
            try:
                temperature = float(input("Enter current temperature: "))
                light = float(input("Enter current light level: "))
            except ValueError:
                print("Invalid sensor value. Must be a number.")
                continue
            controller.evaluate(temperature, light)

        elif command == "rules":
            controller.rulesList()

        elif command == "exit":
            break

        else:
            print("Invalid command.")