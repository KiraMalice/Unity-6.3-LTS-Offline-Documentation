---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.Pause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.Pause.html"
source_sha256: fac2b4134ae1a5bbe6574498d85d6a4afbc16f6fdeafeeb66a9a1a4234dd289e
---

# [PlayableDirector](Playables.PlayableDirector.md).Pause

## Declaration

```csharp
public void Pause();
```

### Description

Pauses playback of the currently running playable.

This method internally invokes [PlayableGraph.Stop](Playables.PlayableGraph.Stop.md) to stop the playable graph time from being automatically updated.
