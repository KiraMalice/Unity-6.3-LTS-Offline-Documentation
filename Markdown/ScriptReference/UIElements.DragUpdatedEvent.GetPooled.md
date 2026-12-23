---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DragUpdatedEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DragUpdatedEvent.GetPooled.html"
source_sha256: e938163ea4f6ded0e4440f31449d444f0d0ac0f551bc17b9fbd041cdb3920266
---

# [DragUpdatedEvent](UIElements.DragUpdatedEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.DragUpdatedEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI drag updated event. |

### Returns

**DragUpdatedEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
