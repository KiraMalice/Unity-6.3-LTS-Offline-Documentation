---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event.html"
source_sha256: dc193d1d87fdb3909f6d8f43a4995ff61173a1acafeffd068dbf286d67a83447
---

# Event

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

A UnityGUI event.

Events correspond to user input (key presses, mouse actions), or are UnityGUI layout or rendering events.  
  
For each event [MonoBehaviour.OnGUI](MonoBehaviour.OnGUI.md) is called in the scripts; so OnGUI is potentially
called multiple times per frame. [Event.current](Event-current.md) corresponds to "current" event inside OnGUI call.  
  
Additional resources: [GUI Scripting Guide](../Manual/GUIScriptingGuide.md), [EventType](EventType.md).

### Static Properties

| Property | Description |
| --- | --- |
| [current](Event-current.md) | The current event that's being processed right now. |

### Properties

| Property | Description |
| --- | --- |
| [alt](Event-alt.md) | Is Alt/Option key held down? (Read Only) |
| [button](Event-button.md) | Which mouse button was pressed. |
| [capsLock](Event-capsLock.md) | Is Caps Lock on? (Read Only) |
| [character](Event-character.md) | The character typed. |
| [clickCount](Event-clickCount.md) | How many consecutive mouse clicks have we received. |
| [command](Event-command.md) | Is Command/Windows key held down? (Read Only) |
| [commandName](Event-commandName.md) | The name of an ExecuteCommand or ValidateCommand Event. |
| [control](Event-control.md) | Is Control key held down? (Read Only) |
| [delta](Event-delta.md) | The relative movement of the mouse compared to last event. |
| [displayIndex](Event-displayIndex.md) | Index of display that the event belongs to. |
| [functionKey](Event-functionKey.md) | Is the current keypress a function key? (Read Only) |
| [isKey](Event-isKey.md) | Is this event a keyboard event? (Read Only) |
| [isMouse](Event-isMouse.md) | Is this event a mouse event? (Read Only) |
| [keyCode](Event-keyCode.md) | The raw key code for keyboard events. |
| [modifiers](Event-modifiers.md) | Which modifier keys are held down. |
| [mousePosition](Event-mousePosition.md) | The mouse position. |
| [numeric](Event-numeric.md) | Is the current keypress on the numeric keyboard? (Read Only) |
| [penStatus](Event-penStatus.md) | Specifies the state of the pen. For example, whether the pen is in contact with the screen or tablet, whether the pen is inverted, and whether buttons are pressed. |
| [pointerType](Event-pointerType.md) | The type of pointer that created this event (for example, mouse, touch screen, pen). |
| [pressure](Event-pressure.md) | How hard pen pressure is applied, normalized between 0 (no pressure) and 1 (maximum pressure). |
| [shift](Event-shift.md) | Is Shift held down? (Read Only) |
| [tilt](Event-tilt.md) | Specifies the angle of the pen relative to the X and Y axes, expressed in radians. |
| [twist](Event-twist.md) | Specifies the rotation of the pen around its axis, expressed in radians. The default value is 0. |
| [type](Event-type.md) | The type of event. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetTypeForControl](Event.GetTypeForControl.md) | Get a filtered event type for a given control ID. |
| [Use](Event.Use.md) | Use this event. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetEventCount](Event.GetEventCount.md) | Returns the current number of events that are stored in the event queue. |
| [KeyboardEvent](Event.KeyboardEvent.md) | Create a keyboard event. |
| [PopEvent](Event.PopEvent.md) | Get the next queued [Event] from the event system. |
