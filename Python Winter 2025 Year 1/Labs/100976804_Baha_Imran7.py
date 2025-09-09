#100976804
#Baha Imran

class ConfigManager:
    def __init__(self, filepath, config):
        self.filepath = filepath
        self.config = config
        self.save_config()

    def load_config(self):
        with open(self.filepath, "r") as file:
            self.config = eval(file.read())
        return self.config
    
    def save_config(self):
        with open(self.filepath, "w") as file:
            file.write(str(self.config))

    def __str__(self):
        return str(self.config)
    

class InvalidTemperatureError(Exception):
    def __init__(self, message="There is a problem with your temperature"):
        super().__init__(message)
    
def parse_temperature(temp_str):
    try:
        float(temp_str[0:-1])
        print("Valid Temperature")
        return temp_str[-1:]
    except ValueError:
        raise InvalidTemperatureError("Value is not a floating-point number")


# Testing the class
settings = {
    "activate_shadow": True,
    "spawn_subprocess": False,
}
# Creating an instance
kernel = ConfigManager("settings.txt", settings)

# Reading config
print(kernel.load_config())

print("--Testing __str__():")
print(kernel)


# Testing the function
parse_temperature("98.6F")

# Testing invalid case
try:
    parse_temperature ("thirty C")
except InvalidTemperatureError as E:
    print("Error:", E) # Gets the message