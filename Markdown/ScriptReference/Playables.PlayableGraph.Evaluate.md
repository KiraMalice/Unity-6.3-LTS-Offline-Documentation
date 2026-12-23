---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.Evaluate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.Evaluate.html"
source_sha256: bad394dc5855ec22236bf968fba5333b9d74675950708eb8e2ffcdd8eb0ab35d
---

# [PlayableGraph](Playables.PlayableGraph.md).Evaluate

## Declaration

```csharp
public void Evaluate(float deltaTime = 0);
```

## Declaration

```csharp
public void Evaluate();
```

### Parameters

| Parameter | Description |
| --- | --- |
| deltaTime | The time in seconds by which to advance each [Playable](Playables.Playable.md) in the graph. |

### Description

Evaluates all the [PlayableOutput](Playables.PlayableOutput.md)s in the graph, and updates all the connected [Playable](Playables.Playable.md)s in the graph.
