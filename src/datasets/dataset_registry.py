dataset={
    
}

def load_dataset(name):
    if name not in dataset:
        raise ValueError(f"Dataset '{name}' is not Available.")
    else:
        return dataset[name]()