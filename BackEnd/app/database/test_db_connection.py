from app.database.connection import test_db_connection

try:
    database_name = test_db_connection()

    print("MySQL connection successful!")
    print("Connected database:", database_name)

except Exception as error:
    print("MySQL connection failed!")
    print("Error:", error)


from app.models import Patient, LaboratorySample, MLPrediction

print("SQLAlchemy models imported successfully!")

print("Patient table:", Patient.__tablename__)
print("Sample table:", LaboratorySample.__tablename__)
print("Prediction table:", MLPrediction.__tablename__)