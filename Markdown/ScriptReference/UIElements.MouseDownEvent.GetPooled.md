---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseDownEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseDownEvent.GetPooled.html"
source_sha256: 62245ce5113710d345d119f8f215d04b28552616ed290a4a66a4767b0d141803
---

# [MouseDownEvent](UIElements.MouseDownEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.MouseDownEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI mouse event. |

### Returns

**MouseDownEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
