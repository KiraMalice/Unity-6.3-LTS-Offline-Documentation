---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/UIE-Input-Events.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/UIE-Input-Events.html"
source_sha256: aae76bc614d340ee9cece23946d4a3b472ff92ef0f3265a34115bfe63f5b0b36
---

# Input events

The `InputEvent` is sent when the user submits text into a text field. This event updates when there is a change in focus, such as a `PointerCaptureOutEvent` that on a touch screen.

For default keyboard inputs, the `inputEvent` fires for each keystroke. `InputEvent` doesn’t fire when the TextField populates from an indirect source, such as an automated script.

The following table describes the input event and its propagation phases:

| **Event** | **Description** | **Trickles down** | **Bubbles up** | **Cancellable** |
| --- | --- | --- | --- | --- |
| [InputEvent](../ScriptReference/UIElements.InputEvent.md) | Sent when data is input to a visual element, typically a control. | **Yes** | **Yes** | **No** |

## Unique properties

**`previousData`**: The former data.

**`newData`**: The new data.

## Event list

### InputEvent

Event sent when data is input to visual elements that implement [TextInputBaseField](../ScriptReference/UIElements.TextInputBaseField_1.md). This event differs from `ChangeEvent` in that it’s sent for every input event in the control, even if the value of the control hasn’t changed.

**`target`**: The element where the input occurred.
