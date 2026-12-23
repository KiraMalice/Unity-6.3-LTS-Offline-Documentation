---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.RebuildGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.RebuildGraph.html"
source_sha256: 6bdd49f3303fcfcfb3fb7f278e7a36608f8de63f60aba773fce1e7afb3a0764c
---

# [PlayableDirector](Playables.PlayableDirector.md).RebuildGraph

## Declaration

```csharp
public void RebuildGraph();
```

### Description

Discards the existing [PlayableGraph](Playables.PlayableGraph.md) and creates a new instance.

When the PlayableDirector starts playback, it creates a PlayableGraph from the assigned PlayableAsset. Use this method when the assigned PlayableAsset has changed and it is necessary to show the changes during playback.  
  
RebuildGraph attempts to maintain the current playback state. For example, if the PlayableDirector has not started playback, RebuildGraph constructs a new PlayableGraph and does not start playback. If the PlayableDirector is playing an existing graph, RebuildGraph stops playback, destroys the graph, creates a new instance of the graph, and resumes playback.
