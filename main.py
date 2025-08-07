from fastapi import FastAPI, HTTPException
from models import CAR, USERS,CARCreate, USERSCreate


app = FastAPI()

@app.get('/')
async def root():
    return {'Luke 18:1':'Then He spoke a parable to them, that men always ought to pray and not lose heart' }


car_inf = {}

# create a list for users
user_list = []



# user to register
@app.post('/user-register')
async def user_register(user_data: USERSCreate):
    for existing_user in user_list:
        if existing_user.email == user.email:
            raise HTTPException(status_code= 400, detail= 'Email already registered.')

    # Create full user object with auto-generated ID  
    user = USERS(**user_data.dict())
    user_list.append(user)
    return  {
        "message": f"User {user.name} has been registered successfully.",
        "user": user
    }

#add to the list:
@app.post('/Add-car')
async def add_car(car_data: CARCreate):
    car = CAR(**car_data.dict())
# Check if a car with same make and model already exists (optional)
    for existing_car in car_inf.values():
        if (existing_car.make == car.make and 
            existing_car.model == car.model and 
            existing_car.year == car.year):
            raise HTTPException(status_code=400, detail='Car already exists.')

    # Store the car using its car_id
    car_inf[car.car_id] = car
    return {
        "message": f"The car {car.make} {car.model} has been added successfully.",
        "car_id": car.car_id
    }


# update car infor
@app.put('/update-car-list')
async def update_car_list(car_id: str, car:CAR):
   if car_id not in car_inf:
        raise HTTPException(status_code=404, detail='Car not found.')

   car.car_id = car_id  # Ensure the ID doesn't change
   car_inf[car_id] = car
   return {"message": f"The car information for {car.make} has been updated successfully."}

# delete car infor
@app.delete('/delete-car')
async def delete_car(car_id: str):
    if car_id not in car_inf:
        raise HTTPException(status_code= 404, detail= 'Car does not exist.')
    delete_car = car_inf.pop(car_id)
    return {"message": f"The car information for {delete_car.make} has been deleted successfully."}

# show list of car
@app.get('/car-list')
async def car_list():
    return {'car_list':list(car_inf.values())}