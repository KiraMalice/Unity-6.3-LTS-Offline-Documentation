---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IMGUIEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IMGUIEvent.GetPooled.html"
source_sha256: 568a8d0a93537b35a327dc512dc1fd94d98ab4cfb8e0f42929188067f2481bd7
---

# [IMGUIEvent](UIElements.IMGUIEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.IMGUIEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | The IMGUI event used to initialize the event. |

### Returns

**IMGUIEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
