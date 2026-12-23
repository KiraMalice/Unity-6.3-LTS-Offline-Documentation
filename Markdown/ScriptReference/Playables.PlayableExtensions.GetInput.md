---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetInput.html"
source_sha256: 6af0bf1c211022fd454cc58a8d520b13f49934c64c7610d67a188c853cbbe7b6
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetInput

## Declaration

```csharp
public static Playables.Playable GetInput(U playable,
int inputPort);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| inputPort | The port index. |

### Returns

**Playable**
[Playable](Playables.Playable.md) connected at the index specified, or null if the index is valid but is not connected to anything. This happens if there was once a Playable connected at the index, but was disconnected via [PlayableGraph.Disconnect](Playables.PlayableGraph.Disconnect.md).

### Description

Returns the [Playable](Playables.Playable.md) connected at the given input port index.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
