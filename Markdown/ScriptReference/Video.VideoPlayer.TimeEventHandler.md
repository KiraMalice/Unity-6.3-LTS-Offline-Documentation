---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.TimeEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.TimeEventHandler.html"
source_sha256: 473a8826559e5fe9194a19ecdf8923e77906c368a994b6524b1cf8f3655fb2c4
---

# [VideoPlayer](Video.VideoPlayer.md).TimeEventHandler

## Declaration

```csharp
public delegate void TimeEventHandler(Video.VideoPlayer source,
double seconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The [VideoPlayer](Video.VideoPlayer.md) that is emitting the event. |
| seconds | Time position. |

### Description

Delegate type for [VideoPlayer](Video.VideoPlayer.md) events that carry a time position.
