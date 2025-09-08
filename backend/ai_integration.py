import os
import random
import config

def process_image(filepath):
    """Mock AI model returns severity and thumbnail path"""
    severity = round(random.uniform(0, 1), 2)

    filename = os.path.basename(filepath) + ".png"
    thumb_path = os.path.join(config.THUMBNAIL_FOLDER, filename)

    with open(thumb_path, "w") as f:
        f.write("mock thumbnail")

    return severity, thumb_path
