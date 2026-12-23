---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseCaptureController.CaptureMouse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseCaptureController.CaptureMouse.html"
source_sha256: 608f59593264699950f86115973ebc0c068122f79b882268d369bba096c2feea
---

# [MouseCaptureController](UIElements.MouseCaptureController.md).CaptureMouse

## Declaration

```csharp
public static void CaptureMouse(UIElements.IEventHandler handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The event handler that captures mouse events. |

### Description

Assigns an event handler to capture mouse events.

If an event handler is already set to capture mouse events, the event handler is replaced with the handler specified by this method.
