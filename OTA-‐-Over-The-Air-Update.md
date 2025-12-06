# Frugal IoT - OTA - Over The Air Updates 

## This doc is a WORK IN PROGRESS - IT MAY BE WRONG, AND IS DEFINITELY INCOMPLETE UNTIL THIS LINE IS REMOVED - Dec 2025

## Summary

OTA (Over The Air Updates) is when a node does an automatic update.

In practice this means its possible to keep a network of deployed devices up to date with any changes made. 

Appropriate controls are in place so that an Organization can control which of its developers can push code that triggers an OTA.

#### Contents
* From the device's perspective
* From the developer's perspective
* Behind the scenes

## From the device's perspective

<img width="33%" align="right" alt="image" src="https://github.com/user-attachments/assets/eae61e91-e410-49e1-9aff-36bd58facc45" />

Each device has a unique Node id, e.g. `esp8266-fb94bb` that comes from the board manufacturer. 

Each device also has an OTA key, which is a combination of its `SYSTEM_OTA_SUFFIX` (e.g. "sht" for the SHT based boards) and its `SYSTEM_OTA_PREFIX` which is usually the dev board used (either the `board` or `variant`).

You can see both of these on the UX under the drop-down for the node name. 

During startup, and then again periodically, the device checks with the server. 
If the version of software the device is running is not the same as that on the server, then the device downloads a new version and restarts.



#### Exceptions

* The Sonoff basic R2 is based on the `ESP8285` chip, which doesn't have enough memory to do an OTA. The basic R4 works fine.
* Devices connecting via the LoRa mesh cannot OTA, LoRa is not high enough bandwidth. They will however update if/when they are connected to a WiFi when they attempt to OTA.

## From the Developer's perspective.

<img width="830" height="697" alt="image" src="https://github.com/user-attachments/assets/4e2fde7d-714c-4e66-8135-4a03d3863d0b" />

The developer needs to have OTAADMIN priviliges. An admin can set that up on the [`Admin` tab](https://frugaliot.naturalinnovation.org/dashboard/admin.html) _(Currently only Mitra can do this)_

Then, on the `OTA` tab, you can choose to u



Warnings
- overwriting dev code 


