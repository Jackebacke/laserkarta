# Load vegetation configuration from a YAML file
import yaml


def load_vegetation_config(file_path):
    """
    Load vegetation configuration from a YAML file.

    Returns:
        dict: The loaded vegetation configuration.
    """
    with open(file_path, "r") as f:
        config = yaml.safe_load(f)
    return config


if __name__ == "__main__":
    # Example usage
    config_file_path = (
        "/Users/jakobnilsson/Orientering/laserkarta/configs/vegetation.yaml"
    )

    vegetation_config = load_vegetation_config(config_file_path)
    print(vegetation_config)
