---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.IPlayableAsset.CreatePlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.IPlayableAsset.CreatePlayable.html"
source_sha256: 1da64a20c4bb7e09eea0d874f61492784f15ebca5ca02568c229a81b7b07f3cc
---

# [IPlayableAsset](Playables.IPlayableAsset.md).CreatePlayable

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
