---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.IsPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.IsPlaying.html"
source_sha256: 3d9f070c7127dc14fb2a58aac6c7bab5df522bf8a17fd6fd3ad2b4e27c14c246
---

# [PlayableGraph](Playables.PlayableGraph.md).IsPlaying

## Declaration

```csharp
public bool IsPlaying();
```

### Returns

**bool**
A boolean indicating if the graph is playing or not.

### Description

Indicates that a graph is presently running.

Return true if [PlayableGraph.Play](Playables.PlayableGraph.Play.md) or has been called on the graph. Returns false if [PlayableGraph.Stop](Playables.PlayableGraph.Stop.md) has been called on the graph. Note that calling [PlayableGraph.Evaluate](Playables.PlayableGraph.Evaluate.md) has no impact on the IsPlaying state.
