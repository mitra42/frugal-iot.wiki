# DRAFT - JUST NOTES FOR NOW 

Buttons are different enough from everything else in Frugal IoT that they have their own data structures. 

A device with a button on it includes it in main.cpp, the most common case is to use the built in button on most dev boards, but a button can be hooked up to any pin. 

```
#ifdef BUTTON_BUILTIN
  Sensor_Button* button = new Sensor_Button("button", "Button", BUTTON_BUILTIN, "red");
  frugal_iot.buttons->add(button)
#endif
```

Each button has a number of OUTtext that can be hooked to different controls.  
These trigger on different kinds of pushes - `singleClick`, `longClick`, `doubleClick` and `tripleClick`.

Not all buttons are equal quality, and I have seen plenty of cases where the experience of a single Click triggers a `longClick` event, or vica-versa. I also find it almost impossible to trigger a `triple` click, so use with care. 
 


* Physical design
* Buttons and controls
* Example - Sonoff
* Example - Carousel

