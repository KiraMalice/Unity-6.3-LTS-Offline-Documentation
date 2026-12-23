---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DragExitedEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DragExitedEvent.GetPooled.html"
source_sha256: ecc8723cbd5ec10add6f7fe3daf4e10e7d50a9d472c8bea69b9ecb824d170065
---

# [DragExitedEvent](UIElements.DragExitedEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.DragExitedEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI drag exited event. |

### Returns

**DragExitedEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
