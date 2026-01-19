from pydantic import BaseModel, Field
from enum import Enum

class FuelType(str, Enum): # value will be choosen from these options
    petrol = "Petrol"
    diesel = "Diesel"
    cng = "CNG"

class SellerType(str, Enum):
    dealer = "Dealer"
    individual = "Individual"

class TransmissionType(str, Enum):
    manual = "Manual"
    automatic = "Automatic"

class CarFeatures(BaseModel):
    Car_Name: str = Field(..., example="Toyota Corolla") # '...' this sign means make it mandetory
    Year: str = Field(..., example=2014)
    Present_Price: float = Field(..., example=5.59)
    Kms_Driven: int = Field(..., example=27000)
    Fuel_Type: FuelType
    Seller_Type: SellerType
    Transmission: TransmissionType
    Owner: int = Field(..., ge=0, le=3, example=0, description="Number of previous owners (0-3)")

class PredictionResponse(BaseModel):
    prediction_price: float = Field(..., example=4.5, description="Predicted price of the car in lakhs")