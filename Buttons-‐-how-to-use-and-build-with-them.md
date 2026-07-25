# Buttons ‐ how to use and build with them

## Constructing a button

Buttons are different enough from everything else in Frugal IoT, in that they have their own data structures rather than running as "modules".

A device with a button on it includes it in main.cpp, the most common case is to use the built in button on most dev boards, but a button can be hooked up to any pin. 

I typically add the following to any sketch so that if the dev board has a button, it is automatically created. 

```
#ifdef BUTTON_BUILTIN
  Sensor_Button* button = new Sensor_Button("button", "Button", BUTTON_BUILTIN, "red");
  frugal_iot.buttons->add(button)
#endif
```

## Wiring a button

Buttons are designed to work well with Controls. 

Each button automatically has a number of `OUTtext` that can be hooked to different controls.  
These trigger on different kinds of pushes - `singleClick`, `longClick`, `doubleClick` and `tripleClick`.

**Warning:** Not all buttons are equal quality, and I have seen plenty of cases where the experience of a single Click triggers a `longClick` event, or vica-versa. I also find it almost impossible to trigger a `triple` click, so use with care. 

For example to wire a single click on the button above to the Carousel control 

```
    button->singleClick->wireTo(frugal_iot.messages->setPath("carousel/select/cycle")); // cycles carousel display
```
Under the hood, this wires up the button so that when it is single-clicked, a message will be sent to `carousel/select/cycle` on this same node.  Of course, as with any message it could be wired to another node. 

#### cycle 

"cycle" is a useful method that is recognized by INuint16, OUTbool and OUTuint16. INuint16 and OUTuint16 will increment to the next number, and then after their `max` will cycle back to the `min`.

In `Control_carousel` `select` is a INuint16 with its `max` set to the index of the last display, so `carousel/select/cycle` flips the `select` between displays. and `act()` renders the selected display. 

#### sonoff - a more complex example.

A good illustration of its use is in `sonoff.ini`. 

```
void Control_Sonoff::dispatch(System_Message &msg) {
  if (msg.module() == id) {
    if (msg.leaf() == "out/cycle") {
      // If cycling state then also set to manual if not already
      if (!manual->value) {
        manual->set(true); // will also send it if changed - TODO-210 should this write to FS as well?
      }
    }
  }
  Control_Hysteresis::dispatch(msg); // Pass on to normal handle of manual - not clear if it writes out/on to FS
}
```
This catches the `out/cycle` message, flicks itself into `manual` state. Then passes it to `Control_Hysteresis` where it will be automatically passed to `out` which is an `OUTbool` and will cycle between true and false. 


