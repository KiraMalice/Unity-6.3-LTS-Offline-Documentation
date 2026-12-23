---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.OnGraphStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.OnGraphStart.html"
source_sha256: b1822d35694a07b4020af4a630d5738af22152ae977e910a56874968804c03f5
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).OnGraphStart

## Declaration

```csharp
public void OnGraphStart(Playables.Playable playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |

### Description

This function is called when the [PlayableGraph](Playables.PlayableGraph.md) that owns this PlayableBehaviour starts.

OnGraphStart is called when the graph starts playing, or on the first invocation of [PlayableGraph.Evaluate](Playables.PlayableGraph.Evaluate.md). Each call to OnGraphStart is paired with OnGraphStop.
