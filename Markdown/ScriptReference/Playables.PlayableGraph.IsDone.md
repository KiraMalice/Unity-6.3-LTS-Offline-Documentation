---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.IsDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.IsDone.html"
source_sha256: c980ef47713f739a27b13fd7b121996a7861d31446129d2a0c5e2ec908925832
---

# [PlayableGraph](Playables.PlayableGraph.md).IsDone

## Declaration

```csharp
public bool IsDone();
```

### Returns

**bool**
A boolean indicating if the graph is done playing or not.

### Description

Indicates that a graph has completed its operations.

Returns true if a graph has [PlayableOutput](Playables.PlayableOutput.md)s, and the source playable on all of its outputs have completed their operations.
