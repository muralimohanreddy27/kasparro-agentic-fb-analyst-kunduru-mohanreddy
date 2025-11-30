def ensure_dir(p): 
    import os
    if not os.path.exists(p): 
        os.makedirs(p)
