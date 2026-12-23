---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.GeometryChangedEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.GeometryChangedEvent.GetPooled.html"
source_sha256: ad1dbafef4b7ec7a1c5cbb2c59455e74841b9e409d64d11cf5b69ce5ec9df447
---

# [GeometryChangedEvent](UIElements.GeometryChangedEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.GeometryChangedEvent GetPooled(Rect oldRect,
Rect newRect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| oldRect | The old dimensions of the element. |
| newRect | The new dimensions of the element. |

### Returns

**GeometryChangedEvent**
An initialized event.

### Description

Gets an event from the event pool, and initializes it with the specified values. Use this method
instead of instancing new events. Use Dispose() to release events back to the event pool.
