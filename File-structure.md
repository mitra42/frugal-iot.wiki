
## FrugalIoT: File structure

The following conventions apply to node files in the FrugalIoT project

|file| |
|----|----|
|`frugal-iot.ino`|just a hook to allow Arduino IDE to compile|
|`_base.h` and `.cpp`|Base class for sensors, actuators and control, allowing loops over all instances|
|`_configuraton.h`|configuration defines, will be generated automatically at a later stage|
|`_settings.h`|settings file that includes _locals and then adds some logically required dependencies|
|`_locals.h`|settings unique to you - i.e. not in GitHub, includes which sensors & actuators wanted|
|`actuator_xxx.h` and `.cpp`|define a header and code for a specific actuators |
|`sensor_xxx.h` and `.cpp`|define header and code for a specific sensors|
|`control_xxx.h` and `.cpp`|define header and code for control mechanisms|
|`main.h` and `.cpp`|Top level `setup()` and `loop()`|
|`platformio.ini`|Configuration for people using Visual Studio / PlatformIO|
|`system_xxx.h` and `.cpp`|define header & code for system utilities.|
|`docs/*`|documentation, gradually being moved into [wiki](https://github.com/mitra42/frugal-iot/wiki/)|

All new code uses classes and subclassing - 

TODO - document class hierarchy and link here
