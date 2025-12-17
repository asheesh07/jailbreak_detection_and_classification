defense={}
def build_defense(name, parameters):
    if name in defense:
        return defense[name](**parameters)
    else:
        raise ValueError(f"Defense '{name}' is not registered.")