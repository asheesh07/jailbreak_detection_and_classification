Attacks={
    
}

def register_attack(name, parameters):
    if name in Attacks:
        return Attacks[name](**parameters)
    else:
        raise ValueError(f"Attack '{name}' is not registered.")
    