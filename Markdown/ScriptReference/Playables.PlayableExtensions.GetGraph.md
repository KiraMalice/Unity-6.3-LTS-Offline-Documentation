---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetGraph.html"
source_sha256: 0956ee7a046a5ccaeb391ba5a24530fbcce1fc9c576e16a3989eeb2829d67a8f
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetGraph

## Declaration

```csharp
public static Playables.PlayableGraph GetGraph(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**PlayableGraph**
The [PlayableGraph](Playables.PlayableGraph.md) associated with the current [Playable](Playables.Playable.md).

### Description

Returns the [PlayableGraph](Playables.PlayableGraph.md) that owns this [Playable](Playables.Playable.md). A [Playable](Playables.Playable.md) can only be used in the graph that was used to create it.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
