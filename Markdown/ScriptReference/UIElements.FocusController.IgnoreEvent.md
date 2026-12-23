---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.FocusController.IgnoreEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.FocusController.IgnoreEvent.html"
source_sha256: 94946bbb64e114597f84ef8baad2326c72e6f1d088559c9f6abc1b9f10c8f307
---

# [FocusController](UIElements.FocusController.md).IgnoreEvent

## Declaration

```csharp
public void IgnoreEvent(UIElements.EventBase evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event to be ignored. |

### Description

Instructs the FocusController to ignore the given event.
This will prevent the event from changing the current focused VisualElement or triggering focus events.

In general this will have no effect if the event is not a
[PointerDownEvent](UIElements.PointerDownEvent.md), [MouseDownEvent](UIElements.MouseDownEvent.md), or [NavigationMoveEvent](UIElements.NavigationMoveEvent.md).
