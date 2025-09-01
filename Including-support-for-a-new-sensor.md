LOTS MORE TO GO HERE - STILL A DRAFT - FOR NOW ADD A NEW ISSUE AND WE'LL ENGAGE THERE

# Frugal IoT - including support for a new sensor

This page is to show you how to add support for a new sensor. If these instructions don't work, then I am happy to assist. 

#### Prerequisites

I'm going to assume 
* You've used FrugalIoT in some form 
* You can code in C++, and Javascript - at least at beginner level
* You know how to use an IDE - preferably PlatformIO plugin on Visual Studio, but the repositories work with Arduino IDE as well.

#### 
This needs expanding

* Clone the Frugal-IoT Repo 
* Create a new example
* Open that example
* Edit the library files and example
* Add support
* Add support to frugal-iot-client
* Add PRs for both 

## Steps to add support

Lets assume you want to add support for the Xyz sensor, 

The main support is added in two files
```
- src
  - sensor_xyz.cpp
  - sensor_xyz.h
```
An example gets built that is just your sensor, talking to the cloud
```
- examples
  - xyz
    - xyz.ino - simple top level 
    - platformio.ini - construction instructions and constants
```
Knowledge of your sensor is added to a few places
- src
  - _settings.h
  - frugal_iot.h

And then its added to the UX - more to come here

The first decision is finding a base class you can look at some of the other `sensor_*.cpp` files at examples, but it usually comes down to a choice between:

* Sensor_Analog - if you are reading an A2D value from a pin
* Sensor_Float - if you are returning a single float value
* Sensor_HT - if you are adding support for a sensor with just Temperature and Humidity (e.g. SHT, or DHT series) 
* Sensor_Uint16 - if you are returning a single, unsigned 16-bit value

Each of these base classes already does most of the work, so you only need to add functions where the behavior differs. Lets go through the ones that are typically overridden  

The second decision is which driver to use, there are a bunch of drivers that cover pretty much any sensor. The ones by Rob Tillart are usually good, I tend to avoid the ones from `Adafruit` which are perfectly good drivers but have a pretty unusual complicated interface - there are currently no examples in the library using them. 

You can also write your own driver - in which case there is some functionality that makes it easier to work with `I2C`, `sensor_ensaht` and `sensor_ms5803` are examples of using this. 

Most of the work is in sensor.cpp so we'll start there.

### sensor.cpp

#### read

Read is overridden for almost all sensors, it should (usually) read the sensor and return a value of the same type (`float` or `uint16_t`) as your sensor will return.  Here's an example from `sensor_bh1750`
```
float Sensor_BH1750::read() {
  float v;
  v = lightmeter.readLightLevel();
  if (isnan(v)) {
      v = 0.0;
  }
  #ifdef SENSOR_BH1750_DEBUG
    Serial.print(F("BH1750:")); Serial.println(v);
  #endif
  return v;
}
```
Here we are calling a function `readlightLevel` provided by the `BH1750` library. Typically the function includes some a debugging statement. 



