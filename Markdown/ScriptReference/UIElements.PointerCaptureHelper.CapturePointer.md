---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureHelper.CapturePointer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureHelper.CapturePointer.html"
source_sha256: bb60be28cda7b4e2e663f75074300ef2c2eb1d2770f29d9478cabede2380648d
---

# [PointerCaptureHelper](UIElements.PointerCaptureHelper.md).CapturePointer

## Declaration

```csharp
public static void CapturePointer(UIElements.IEventHandler handler,
int pointerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The VisualElement that captures the pointer. |
| pointerId | The pointer to capture. |

### Description

Captures the pointer.

When a VisualElement captures a pointer, all pointer events—except PointerOverEvent, PointerOutEvent, PointerEnterEvent, PointerLeaveEvent—
are sent to the element, regardless of which element is under the pointer.  
  
 Pointer events that would normally bubble up or trickle down are instead sent exclusively
to the capturing element.  
  
 If a pointer capture is requested during the propagation of an existing event, then the capture
only takes effect after the ongoing event has been fully dispatched and propagated.
  
**Note**: Events determine their target and propagation path when they are dispatched,
not necessarily when they are sent. If an event is sent during another event's propagation,
then the new event is added to an event queue and processed after the current event and all other events
in the queue before it have been fully dispatched and propagated.
