from .main_hoist import MainHoist
from .boom import Boom
from .base_crane import BaseCrane

class Crane:
    base_crane: BaseCrane
    boom: Boom
    main_hoist: MainHoist

    def __init__(self) -> None:
        pass
    

