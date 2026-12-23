---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-dismissed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-dismissed.html"
source_sha256: ee9017d1d3fc3dfd4d4ec8ec285c1c10d22aa6589184d2ae459f85126ad935b7
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).dismissed

## Declaration

```csharp

```

### Returns

**void**
`true` if the action succeeds and `false` otherwise.

### Description

Event invoked when the user performs a "dismiss" action when focused on the accessibility node.

Subscribe to this event if the visual element that the node represents can be revealed modally or in a
hierarchy. For example, you might subscribe to this event if the node represents a dialog box to give users
a deliberate dismiss action that closes it.
  
  
Your callback should dismiss the visual element represented by the node. After performing any tasks, return
an appropriate value to indicate success or failure.
  
  
On Android, subscribing to this event enables the "dismiss" action and prompt screen reader to provide
instructions on how to activate it. This action is available in the TalkBack local context menu and is
different from the "back" system gesture, which activates the Back button of the device.
  
  
**Platform support**: This event is not triggered on Windows. To dismiss a view on Windows, bind your
"dismiss" code to the **Escape** key.
