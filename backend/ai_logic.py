def assign_priority(amount, days):
    if amount > 50000 or days > 90:
        return "High"
    elif amount > 20000 or days > 45:
        return "Medium"
    else:
        return "Low"

def assign_dca(priority):
    if priority == "High":
        return "DCA Alpha"
    elif priority == "Medium":
        return "DCA Beta"
    else:
        return "DCA Gamma"
