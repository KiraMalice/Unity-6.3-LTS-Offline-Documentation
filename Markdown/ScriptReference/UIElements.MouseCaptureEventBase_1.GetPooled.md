---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseCaptureEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseCaptureEventBase_1.GetPooled.html"
source_sha256: c300b18a8dacfc603d8ea67301688e469c366d3a1ccec2bc5a79a4f17c422466
---

# [MouseCaptureEventBase<T0>](UIElements.MouseCaptureEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(UIElements.IEventHandler target,
UIElements.IEventHandler relatedTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The handler taking or releasing the mouse capture. |
| relatedTarget | The related target. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
