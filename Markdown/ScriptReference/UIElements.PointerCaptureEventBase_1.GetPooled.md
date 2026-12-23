---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerCaptureEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerCaptureEventBase_1.GetPooled.html"
source_sha256: 25921a3e09840392936577333b7c2fe6d3bef1f0b9873746c6320ca8da5d4343
---

# [PointerCaptureEventBase<T0>](UIElements.PointerCaptureEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(UIElements.IEventHandler target,
UIElements.IEventHandler relatedTarget,
int pointerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | For PointerCapture and MouseCapture events, the element that captures the pointer. For PointerCaptureOut and MouseCaptureOut events, the element that releases the pointer. |
| relatedTarget | For PointerCaptureEvent and MouseCaptureEvent, returns the element that loses the pointer capture, if any. For PointerCaptureOutEvent and MouseCaptureOutEvent, returns the element that captures the pointer. |
| pointerId | The pointer that is captured or released. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
