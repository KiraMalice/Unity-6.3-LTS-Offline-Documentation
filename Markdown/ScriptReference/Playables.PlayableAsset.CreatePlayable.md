---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableAsset.CreatePlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableAsset.CreatePlayable.html"
source_sha256: b79bb23369c0dcc43dcf40f4de76139d3c5e1e8733bbb15ddfd4063bd5c45d5a
---

# [PlayableAsset](Playables.PlayableAsset.md).CreatePlayable

## Declaration

```csharp
public Playables.Playable CreatePlayable(Playables.PlayableGraph graph,
GameObject owner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The graph to inject playables into. |
| owner | The game object which initiated the build. |

### Returns

**Playable**
The playable injected into the graph, or the root playable if multiple playables are injected.

### Description

Implement this method to have your asset inject playables into the given graph.
