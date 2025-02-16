from typing import Tuple
from ..utils.calc_helpers import calculate_unit_vector_float


class MainHoist:
    
    unit_vector:  Tuple[float,float, float]
    

    def __init__(self, start_location, end_location) -> None:
        

        unit_vector = calculate_unit_vector_float(
            start_location[0],
            start_location[1],
            start_location[2],
            end_location[0],
            end_location[1],
            end_location[2],
            )