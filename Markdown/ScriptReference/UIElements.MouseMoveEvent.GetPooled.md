---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseMoveEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseMoveEvent.GetPooled.html"
source_sha256: f86ccc84f2d4bef1ef3faf8ead1bd29b2c95ce8328bded16e6086ffd5a43361e
---

# [MouseMoveEvent](UIElements.MouseMoveEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.MouseMoveEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI mouse event. |

### Returns

**MouseMoveEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
