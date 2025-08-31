import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def validate_inputs(inputs: list = []) -> bool:
    """Validation function to check if input parameters are greater than 0 and are float values

    Args:
        inputs (list, optional): Input parameters. Defaults to [].

    Returns:
        bool: Boolean flag to indicate if validation is passed
    """
    dtypes = (float, int)
    if len(inputs) == 0:
        return False
    for input in inputs:
        if not isinstance(input, dtypes):
            return False
        if input <= 0.0:
            return False
    logger.info("validation passed")
    return True


def get_volume(
    width: float | int, height: float | int, length: float | int
) -> float | int:
    """Volume calculation

    Args:
        width (float | int): _description_
        height (float | int): _description_
        length (float | int): _description_

    Returns:
        float | int: volume of the package
    """

    volume = width * height * length

    return volume


def sort(
    width: float | int,
    height: float | int,
    length: float | int,
    mass: float | int,
    bulky_volume_threshold: float | int = 1000000,
    bulky_dim_threshold: float | int = 150,
    mass_threshold: float | int = 20,
) -> str:
    """Sorting function designed to sort packages based on the following rules:

    - A package is **bulky** if its volume (Width x Height x Length) is greater than or equal to 1,000,000 cm³
    or when one of its dimensions is greater or equal to 150 cm.
    - A package is **heavy** when its mass is greater or equal to 20 kg.

    Ouput types:
    - **STANDARD**: standard packages (those that are not bulky or heavy) can be handled normally.
    - **SPECIAL**: packages that are either heavy or bulky can't be handled automatically.
    - **REJECTED**: packages that are **both** heavy and bulky are rejected.


    Returns:
        str: package type.
    """
    if not validate_inputs([width, height, length, mass]):
        raise Exception(
            "Input parameters must be greater than zero and float or int dtypes"
        )

    volume = get_volume(width, height, length)

    bulky_volume = volume >= bulky_volume_threshold
    bulky_size = False

    for dim in [width, height, length]:
        if dim >= bulky_dim_threshold:
            bulky_size = True

    bulky = bulky_volume or bulky_size

    heavy = mass >= mass_threshold

    package_type = "STANDARD"
    if bulky and heavy:
        package_type = "REJECTED"
    elif bulky or heavy:
        package_type = "SPECIAL"

    return package_type


if __name__ == "__main__":
    logger.info(f"Package type: {sort(50, 50, 50, 20)}")
