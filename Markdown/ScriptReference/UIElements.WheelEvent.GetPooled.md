---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.WheelEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.WheelEvent.GetPooled.html"
source_sha256: dd61468369ea4a9eb9657eeb3bd6718cfdf316437076482d683138bb16e98fda
---

# [WheelEvent](UIElements.WheelEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.WheelEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | A wheel IMGUI event. |

### Returns

**WheelEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
