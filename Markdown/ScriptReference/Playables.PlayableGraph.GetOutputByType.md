---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.GetOutputByType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.GetOutputByType.html"
source_sha256: b08fde69655a028d759e99a71d8a1209f8bd0b62f829a6104bad229372857555
---

# [PlayableGraph](Playables.PlayableGraph.md).GetOutputByType

## Declaration

```csharp
public Playables.PlayableOutput GetOutputByType(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The output index. |

### Returns

**PlayableOutput**
The [PlayableOutput](Playables.PlayableOutput.md) at the given index among all the [PlayableOutput](Playables.PlayableOutput.md) of the same type `T`.

### Description

Get [PlayableOutput](Playables.PlayableOutput.md) of the requested type at the given index in the graph.
