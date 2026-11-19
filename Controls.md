# Frugal IoT - Controls

Frugal IoT intrinsically deals with the idea of a `Control`, an module that has `inputs`, `wired` to sensors, performs some calculations, and sets its `outputs` which are `wired` to actuators. 

Some simple controls are included in the library, and in the examples, such as the Sonoff, allowing - without programming - to, for example deploy one device with a temperature sensor, and a Sonoff controlling a fan.

Its relatively easy to build your own control logic and include in an app, whether that is controlling, or sensing on the same device or on others. 

There are different levels of engagement with Controls, depending on whether you want to use a control or write your own. 

### Using a Control

<img width="158" height="267" alt="image" align="right" src="https://github.com/user-attachments/assets/1453c934-5854-464c-bd4e-6b6c620192f5" />

Some of the examples have Controls built in. For example if you have a `Sonoff`, or a `SHT` then `examples/sonoff` and `examples/sht` both include a `Control_Hysterisis` (yes, this is miss-spelled, and awaiting a global fix across multiple repos! TODO)

To use this control, you can adjust the settings, so that for example when the value `Now` is `greater than` `25` then the Output turns on.

#### Hysteresis (or Hysterisis)

A switch that turns on above 25, and off below 25, is not very useful, as it will flicker on and off around the transition value.  This is particularly true if for example, the output turns on a fan, that immediately drops the temperature below 57 and turns off.  

In practice, you want `Hysteresis`, e.g. a switch that turns on at 27, and off at 23, which is how room thermostats etc work.

#### Wiring a Control

The power of the controls is that they can be `wired` to other devices. 

<img width="156" height="80" alt="image" align="left" src="https://github.com/user-attachments/assets/63e6ed35-1098-40d2-80fa-92a1f5d2de72" />

Expand the `Now` and you'll see it is wired to this devices Temperature

<br clear="both"/>

<img width="166" height="98" alt="image" src="https://github.com/user-attachments/assets/09921fdc-eb44-4d89-8212-850d5a4b3a01" />

Click on the current value, and you'll be offered a list of compatible sensors to connect to.

<br clear="both"/>

You can connect to other devices, so for example if you have both a SHT and a Sonoff in the same `project`, 
you can connect the `Out`, to for example the Relay on the Sonoff. 

## Including an existing Control in an application

To include an existing control in an app, see examples/sht/sht.ino or examples/sonoff/sonoff.ino
```
// Create a new Control_Hysterisis, set its value, number of decimal points, min and max
Control_Hysterisis* cb = new Control_Hysterisis("cpntrol_hysterisis", "My Control", 50, 1, 0, 100);

// Add it to the `controls` so it will get messages etc
frugal_iot.controls->add(cb);
```
It can either be wired to inputs or outputs in the app's code, or left to the user to change in the UI.
```
// Wire its input from the SHT's temperature, and its output to the built-in LED
cb->wireFrom(sht->temperature)->wireTo(frugal_iot.led);
```
An input wires **from** something, an output wires **to** something. Called on a whole module
(`cb->wireFrom(...)`, `cb->wireTo(...)`) they use the module's default input or output. A module
has a default only where it is obvious: when it has exactly one input (or output), or where one is
clearly the main one - `Control_Hysteresis` uses `now` and `out`, and `frugal_iot.led` (the
built-in LED, added automatically) uses `on`. A sensor with several outputs, such as the SHT
(temperature and humidity), has no default, so name the one you want, as above. Any other input or
output can be wired directly:
```
cb->inputs[2]->wireFrom(sht->humidity);              // input <- a named output
cb->outputs[0]->wireTo(relay);                       // output -> that actuator's default input
cb->inputs[0]->wireFrom("dev/project/esp32-123456/sht/temperature"); // input <- a topic, e.g. another node
```
Because these calls each return the module, they chain, and can go straight into `add()`:
```
frugal_iot.controls->add((new Control_Oled_Single("Control OLED", "%", "Soil moisture"))->wireFrom(soil));
```
Note that the `wired` connections are remembered in the `SPIFFS` file system, and reloaded at boot, and also remembered on the MQTT server.

## Developing your own Control Class

Lets say you want to build your own climate control system. With a bunch of sensors, and actuators (e.g. relay controlled fans & heaters). Including a number of Control_Hysteresis, and wiring them together, might not be sufficient or might add unwanted complexity. What is typically wanted is the ability to make decisions based on current, and possibly prior, data and then set outputs on this device or others. 

Adding a custom Control class is the way to do this.
[`examples/lcd_ht`](https://github.com/mitra42/frugal-iot/tree/main/examples/lcd_ht) gives the basics - a control that takes temperature and humidity and makes a message for an LCD.

In [`lcd_ht.ino`](https://github.com/mitra42/frugal-iot/blob/main/examples/lcd_ht/lcd_ht.ino) you'll see where the custom control is created, and wired to sensors and actuators.

Then in [`control_lcd_ht.cpp`](https://github.com/mitra42/frugal-iot/blob/main/examples/lcd_ht/control_lcd_ht.cpp) you find the `constructor`
```
Control_LCD_HT::Control_LCD_HT()
: Control("control_lcd_ht", "LCD SHT", std::vector<IN*>{}, std::vector<OUT*>{}),
```
which passes the standardized parameters (id, name) to `Control`; a constructor can also take custom parameters.

It then creates the inputs e.g.
```
temperature(new INfloat("control_lcd_ht", "temperature", "Temperature", 0.0f, 1, -40, 85, "#ff0000", true)),
```
and outputs e.g.
```
message(new OUTtext("control_lcd_ht", "message", "Message", "", "#ffffff", true))
```

The key function needed is `act()`. 

This function is called whenever any of the inputs have changed. 

This is where any calculations are made, and can be as simple, or complex, as needed. Typically it will look at the inputs, make a decision, and `set` an output.

Usually, that is all that is needed, as the call to `set` will send the result wherever it is wired. 

#### Adding to UX

If you have a user defined control on a device, then the UX will do its best to display it. At startup, your device sends some configuration data to the server, and that will be used for a best-effort to display this. 

There are ways to improve this "best-effort" display. 

In the frugal-iot-server repo's [`schema`](https://github.com/mitra42/frugal-iot-server/tree/main/config.d/schema) directory is the UX definition of each module (A `control` is a `module`). 

Typically a control is defined in terms of some already existing UX elements, so for example the `Control_Hysteresis` is defined as 
```
controlhysteresis:
  name: Control
  topics:
    - leaf: now
      leaf_from: controlfloat
      name: Now
    - leaf: greater
      leaf_from: controlintoggle
      name: Greater Than
    - leaf: limit
      leaf_from:  controlfloat
      name: Limit
    - leaf: hysterisis
      leaf_from: controlfloat
      name: Hysterisis
      max:  100
      wireable: false
    - leaf: out
      leaf_from: controlouttoggle
      name: Out
```
Notice how `now` is defined in terms of `controlfloat` which is defined in [`topics.yaml`](https://github.com/mitra42/frugal-iot-server/blob/main/config.d/schema/topics.yaml) so `controlfloat` is defined as: 
```
controlfloat:
  #[leaf, name] should be overridden
  min:      0
  max:      100
  type:     float
  display:  text
  color:    black
  wireable: true
  rw:       w
  retain:   true
```
In the modules.yaml file, we overrode the name and id of the field. 
```
    - leaf: now
      leaf_from: controlfloat
      name: Now
```
but we can also override other values such as its color, its range etc. Note that some of these values (such as `min` and `max`) are also defined on the device and will override the values in the UX. 

If you have written your own control, feel free to submit a PR to add your control definition (or [open an issue](https://github.com/mitra42/frugal-iot-server/issues/new/choose) if you don't know how to submit a PR.

## Posting readings to a web server - Control_HttpPost

`Control_HttpPost` sends the current value of each of its inputs to a URL as an HTTP POST. It is
the general mechanism for "my readings have to reach some server of my own" - a logging script, a
local hub with no MQTT, a Google Sheet (`Control_Gsheets` is a subclass of it).
```
Control_HttpPost* cp = new Control_HttpPost("hub", "My hub", "http://192.168.4.1/ingest", true);
frugal_iot.controls->add(cp);
cp->track("moisture", soil);                              // an input wired from a sensor's default output
cp->track("temperature", frugal_iot.messages->path("sht/temperature")); // or from any topic
```
With the last paramater `true`, it will post `moisture=42.0&temperature=23.5` (form-urlencoded) once per cycle.

Set to false, or leave that parameter out and it posts whenever an input changes instead.

The post is made from `loop()`, only while WiFi is connected, and the node is held awake until it
has been made, up to `CONTROL_HTTPPOST_TIMEOUT_MS` (30 s), after which the post is dropped rather than queued. A URL starting `https://` works, without checking the server's certificate.

For a server that wants something other than `name=value&...`, subclass it and override `body()`,
and `contentType()` if it is not a form. `control/gsheets.cpp` is the shortest example - JSON with a timestamp.

## Controls and buttons (as in examples/sonoff)

Controls and buttons work well together. For example
```
Sensor_Button* button = new Sensor_Button("button", "Button", BUTTON_BUILTIN, "red");
frugal_iot.buttons->add(button);
button->singleClick->wireTo(frugal_iot.messages->setPath("carousel/select/cycle"));
```
adds a Button to the project, then wires it to a `carousel/select/cycle`
which has a single input and selects one of a list of displays.

## Time and Controls

Controls can also interact with time - for example `control_blinken.cpp` you find
```
// In the constructor ... 
  blink_next_ms(0)  // Not sleep-safe timer
  // timer_index(frugal_iot.powercontroller->timer_next()) // For deep sleep safe timer - grab one of the RTC timers


void Control_Blinken::timer_set(unsigned long secs) {
  blink_next_ms = millis() + secs*1000;
  //frugal_iot.powercontroller->timer_set(timer_index, secs); // Alternative if want sleep safe timer
}
bool Control_Blinken::timer_expired() {
 return millis() >= blink_next_ms;  // Non sleep safe
 // return frugal_iot.powercontroller->timer_expired(timer_index); // Sleep safe 
}

void Control_Blinken::act() {
  // If calling act, then we know blinkSpeed changed
  blinkOn = inputs[0]->floatValue();
  blinkOff = inputs[1]->floatValue();
  timer_set( outputs[0]->boolValue() ? blinkOn : blinkOff);
}

void Control_Blinken::loop() {
  if (timer_expired()) {
    bool next = !outputs[0]->boolValue();
    ((OUTbool*)outputs[0])->set(next); // Will send message
    timer_set(next ? blinkOn : blinkOff);
  }
}

```
The `act` changes the on and off times of the blink in response to inputs, while the `loop` flips state if the timer is up, and sends the message.

Be careful ... `millis()` resets during Deep Sleep, if your control cares about times across sleeping, instead use the RTC-saved timers, (see the commented out lines above)
