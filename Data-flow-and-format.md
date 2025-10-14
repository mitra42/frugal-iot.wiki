# Frugal-IoT data flow and format 

This is a high level view of the data flow at different points in the architecture. 

![Frugal Iot - architecture - high level](https://github.com/user-attachments/assets/279644d5-edb3-48cc-af66-c8845678a158)
(note this diagram needs updating to show the meshing of nodes)

See [System Architecture](https://github.com/mitra42/frugal-iot/wiki/Frugal-IoT-%E2%80%90-Systems-Architecture-%E2%80%90-top-level) for a high level description of this architecture, which won't be repeated here. 

### Message structure

#### Topic, value pairs
Most messages consist of a regular pattern, for example `dev/lotus/esp32-1234/sht30/temperature`=`30.1`

Unpacking that 

Field        | Example     | Explanation
-------------|-------------|------------
organization | dev         | The organization, this is the boundary for permissions and display
project      | lotus       | Typically a site, but it can be any grouping the organization decides on
node         | esp32-1234  | Unique node id, part of each chip and unchangeable
module       | sht30       | Typically a single sensor e.g. SHT or Soil sensor or an Actuator like a relay or led
sensor       | temperature | A value from the module e.g. the SHT has temperature an humidity.
parameter    | max         | An extra value relating to the sensor, typically used for configuration note

The value is a string, but is constrained by configuration as for example, text, float, uint16, boolean

#### Subscription

There are also subscription messages which are just a topic 

There is currently no unsubscription, but this may be added.

#### QOS and Retain

MQTT adds two topics 

Retain - which means the broker should remember the last value sent - this is almost always set to true, 
QOS: 0=None; 1=At least received once; 2=Sent exactly once

We typically use "1" to make sure messages get through, but note there is some de-duplication in outgoing messages. 

### Node encapsulation and transmission

These messages are encapsulated and stored in different ways but the basic semantics is always the same. 

#### Node to Node via LoRaMesher

A Lora Message might be for example: `11dev/lotus/esp32-1234/sht30/temperature:30.1`

Where the first character is the QOS, second is Retain and the rest is `topic` `:` `value`

For subscriptions: the message `11subscribe:dev/lotus/esp32-1234/sht30/temperature` would be sent. 

The LoRa Mesher packet keeps track of sending and receiving nodes, and gateway maps nodes to subscriptions. 

#### Node, or Gateway node to MQTT

Is just an MQTT message with the topic and value, it is NOT timestamped, and not encoded in JSON. 

#### Logger storage

The logger stores incoming messages in CSV files. 


TO BE CONTINUED ...

