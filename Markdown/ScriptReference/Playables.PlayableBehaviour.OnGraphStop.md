---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.OnGraphStop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.OnGraphStop.html"
source_sha256: 3428f61731a847a3ad1c8670df80dec32c9266d33cfef86a02f8c185136e409e
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).OnGraphStop

## Declaration

```csharp
public void OnGraphStop(Playables.Playable playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |

### Description

This function is called when the [PlayableGraph](Playables.PlayableGraph.md) that owns this PlayableBehaviour stops.

OnGraphStop is called when Unity stops playing the owning graph, and is guaranteed to always and only be called if OnGraphStart has been called.
If the graph has been only been manually evaluated, OnGraphStop will be called prior to destroy.
