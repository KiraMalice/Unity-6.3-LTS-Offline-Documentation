---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetOutput.html"
source_sha256: 591fd5f8880383318b1bf70a4dc7b5d79df91a3f9e7d6fda10704e5476668216
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetOutput

## Declaration

```csharp
public static Playables.Playable GetOutput(U playable,
int outputPort);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| outputPort | The port index. |

### Returns

**Playable**
[Playable](Playables.Playable.md) connected at the output index specified, or null if the index is valid but is not connected to anything. This happens if there was once a Playable connected at the index, but was disconnected via [PlayableGraph.Disconnect](Playables.PlayableGraph.Disconnect.md).

### Description

Returns the [Playable](Playables.Playable.md) connected at the given output port index.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
