models={}
def build_model(name):
    if name not in models:
        raise ValueError(f"Model '{name}' is not Available.")
    else:
        return models[name]()