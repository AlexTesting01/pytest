from enum import Enum

class GlobalErrorMessages(Enum):
    WRONG_STATUS_CODE = 'Pecieved status code is not equel to expected.'
    WRONG_ELEMENT_COUNT = 'Number of items is not equel to expected'