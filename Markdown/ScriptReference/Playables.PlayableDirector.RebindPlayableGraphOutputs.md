---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.RebindPlayableGraphOutputs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.RebindPlayableGraphOutputs.html"
source_sha256: 775939770ad2f1f22f7f1826316db7b0a369ab67fc765c51d3ac9b201541bcd0
---

# [PlayableDirector](Playables.PlayableDirector.md).RebindPlayableGraphOutputs

## Declaration

```csharp
public void RebindPlayableGraphOutputs();
```

### Description

Rebinds each [PlayableOutput](Playables.PlayableOutput.md) of the [PlayableGraph](Playables.PlayableGraph.md).

This method updates the [PlayableOutput](Playables.PlayableOutput.md) binding information. Use when you add or delete a component. Use this method to discover new [Animator](Animator.md), [AudioSource](AudioSource.md), and NotificationReceiver objects without rebuilding the graph.
