---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseUpEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseUpEvent.GetPooled.html"
source_sha256: e373b91dbe391eef8581d9d1ab92acb5048746807a5c9a1e1af40cfcc930736f
---

# [MouseUpEvent](UIElements.MouseUpEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.MouseUpEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI mouse event. |

### Returns

**MouseUpEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
