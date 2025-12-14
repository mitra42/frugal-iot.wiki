# Frugal IoT - power design

***

Note that Tarun at GDT is actively (as of Nov 2025) working on building something like this - his material is at [IoT-GDT/wiki](https://github.com/Tarun455/IoT-GDT/wiki/Hardware-Setup) and issues he is facing at [IOT-GDT#5](https://github.com/Tarun455/IoT-GDT/issues/. ) and [IOT-GDT#9](https://github.com/Tarun455/IoT-GDT/issues/9.

Also see active issues [#23 for software](https://github.com/mitra42/frugal-iot/issues/23)and [#103 for hardware](https://github.com/mitra42/frugal-iot/issues/103)
***


So far, I'm finding light sleep working and deep sleep, but it seems to be dependent on processors and boards how much power releaf. 

To test - put a USB current tester like 

This document is a working document for designing power systems for Frugal IoT sensors.

A lot of the cost of sensors can be the power system.
For this project to succeed we need affordable solutions for a variety of scenarios.

#### Goals are:

* An appropriate level of reliability for the situation.
* Not adding unnecessary costs to simple scenarios.
* Being able to assemble in-country from easily available parts. 
* In particular to avoid shipping batteries more than necessarily - they are heavy, and often get stuck in customs, or subject to import duty, and may have safety regulations for air shipping.

#### Some typical scenarios include

* The simplest - the sensor can be rung from a USB power supply off the mains. 
* Powered by a swap-able battery pack, that is recharged back at base.
* Powered from a nearby solar panel. 

#### Design ideas that come from the Goals and Scenarios

* Use off the shelf boards, ideally with zero custom PC design/etch/build. 
* Use ubiquitous 18670 batteries
* Separate sensor from power, so for the simple scenario a sensor+dev board with a USB socket/cable is sufficient and incurs no extra costs.
* Build a unit that can be powered by a solar panel, and power the sensor via its USB.

## Straw person design - please critique ! 

My initial idea is ...

<img width="465" alt="Screenshot 2025-03-22 at 12 02 20 PM" src="https://github.com/user-attachments/assets/6d228a22-10a1-4e63-894c-a4332f8ef7c4" />

where: 
* Solar panel is off the shelf low voltage 4-6V - lots of suppliers, 1W costs about €2 and 4W cost about €4 
* Board A is a solar panel to battery charger, for example [this one](https://www.aliexpress.com/item/1005006140602839.html?), based on the CN3163 is €0.93, or [this one](https://www.aliexpress.com/item/1005006628444685.html) based on the CN3065 for €1.33
* Board B is a battery to USBA e.g. [this one](https://www.aliexpress.com/item/1005006581658684.html) for €0.93 
* Battery is 18650 which in quantity 10 are about €0.73 - but note many of the batterys on Ali have a reputation for being under-spec. 
* The battery would potentially be in a holder such [as this](https://www.aliexpress.com/item/1005005084346241.html) for €0.34
 
So total cost around €2+€0.93+€0.93+€0.73+€0.34 = €4.93

**Note I still need to do the power calculations - one or more of these items could easily be under-specified ! **

#### Alternatives
* There are boards that combine A + B, but they don't appear to work with the range of voltage to be expected from a solar panel over a day. For example [this](https://www.aliexpress.com/item/1005006581658684.html) at €0.93 has a specified input voltage of 3-5V so will not work well with typical solar panels at 4-6V, but may be appropriate for scenarios where its expected to use some other form of intermittent 5V power.  
* For larger power needs, there are boards that charge multiple 187550's like [this](https://www.aliexpress.com/item/1005006839092478.html?) for €1.09 but but its unlikely it would work well with solar. 

### Power Calculations

The following table suggests that:
* Device tested required of order of 2880 mWH/day 
* This is without doing any power minimization which from experience can drop this by as much as a factor of 10.
* A single 18650 battery holding 9065mWH would hold approx 3 days charge, sufficient for some, but not all, bad weather. 
* These batteries are reputedly often over-specified (i.e. hold a lot less than advertised). 
* Boost is way over specified at > 600mA, but its < €1 so probably not worth hunting something cheaper.
* Solar panel output at 550mA is well within capacity of charger (1000mA) and battery (1079mA at 1/2C). 
* Solar panel at 17 capacity factor (equivalent to 4 hours at peak power) is 13Wh/day that is 50% more than needed to charge battery in one day. 

This gives us a system that - even before power is optimized on the sensor - should take one day's sun, and give 3 days power. 

  |   | Volts | mAmps | mW | Capacity Factor | mAh | mWH/day |  
-- | -- | -- | -- | -- | -- | -- | -- | --
Solar panel | Out | 6 | 550 | 3300 | 0.17 |   | 13200 |  
Charger | In | 5 | 1000 | 5000 |   |   |   | Input 4.4-6
  | Out | 4.2 | 1000 | 4200 |   |   |   |  
Battery | In | 4.2 | 1079 | 4533 |   | 2158 | 9065 | Presume charging at 1/2C
  | Out | 3.7 | 7000 | 25900 |   | 2450 | 9065 |  
Boost | In | 3.7 | 811 | 3000 |   |   |   | Vin=0.9-5V
  |   | 5 | 600 | 3000 |   |   |   | Output current isn't specified on page
Device |   | 5 | 24 | 120 | 1 |   | 2880 | Might not be good test


** Critique of the above is welcome **