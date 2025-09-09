# Royal Rentals

## Description
This is a simple Car Rental System implemented in Python using the Tkinter library for the graphical user interface (GUI). The application allows users to rent and return vehicles, view vehicle availability, and display vehicle images.

## Features
- View available vehicles and their rental prices.
- Rent a vehicle by entering its ID or model name.
- Return a rented vehicle by entering its ID or model name.
- Display images of vehicles (if images are available).
- Save and load vehicle data from a file (`vehicles.txt`).

## Requirements
- Python 3.x
- Tkinter (comes pre-installed with Python)

## Installation
1. Clone or download this repository.
2. Ensure you have Python installed on your system.
3. Place the `vehicles.txt` file in the same directory as the script.
4. If you have vehicle images, ensure they are in the correct file path as referenced in `vehicles.txt`.

## Usage
1. Run the script:
   ```bash
   python car_rental.py
   ```
2. Click on "Click to Continue" to enter the main menu.
3. Select a vehicle from the list to view its image (if available).
4. Enter a vehicle ID or model name in the input field to rent or return a vehicle.
5. Click "Rent Vehicle" to rent or "Return Vehicle" to return a rented vehicle.

## File Structure
- `car_rental.py`: Main script containing the application logic.
- `vehicles.txt`: Data file storing vehicle information in the format:
  ```
  vehicle_id,model,price_per_day,availability,image_path
  ```
- `menu_image.png`: Menu image file.
- Vehicle images stored in the specified paths in `vehicles.txt`.

## Example `vehicles.txt`
```
1,Toyota Camry,40.0,True,images/camry.png
2,Honda Civic,35.0,False,images/civic.png
3,Ford Mustang,60.0,True,images/mustang.png
```

## Notes
- The system will display an error message if `vehicles.txt` is missing.
- The list of vehicles is color-coded:
  - **Green** for available vehicles.
  - **Red** for rented vehicles.


## Authors
Baha Imran
Sam Khanna
