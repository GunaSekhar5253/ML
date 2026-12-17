
from app.services.prediction_service import (
    predict_laboratory_result
)


# Test 1: Normal-like record
normal_record = {
    "hemoglobin": 13.5,
    "wbc": 8500,
    "platelets": 275000,
    "glucose": 105,
    "creatinine": 0.95
}

result = predict_laboratory_result(normal_record)

print("\nNormal-like record:")
print(result)


# Test 2: Unusual record
unusual_record = {
    "hemoglobin": 13.5,
    "wbc": 35000,
    "platelets": 275000,
    "glucose": 105,
    "creatinine": 0.95
}

result = predict_laboratory_result(unusual_record)

print("\nUnusual record:")
print(result)
