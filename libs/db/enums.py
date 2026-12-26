from enum import StrEnum

class BatchStatus(StrEnum):
    PENDING = 'pending'
    RUNNING = 'running'
    FINISHED = 'finished'
    FAILED = 'failed'

class ModelType(StrEnum):
    PATCHCORE = 'patchcore'
    PADIM ='padim'
    EFFICIENTAD = 'efficientad'

class InspectionResult(StrEnum):
    OK = 'ok'
    NOK = 'nok'
    REVIEW = 'review'

class InspectionStatus(StrEnum):
    COMPLETED = 'completed'
    FAILED = 'failed'

