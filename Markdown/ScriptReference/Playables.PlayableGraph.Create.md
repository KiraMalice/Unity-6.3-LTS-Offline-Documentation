---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableGraph.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableGraph.Create.html"
source_sha256: e23bfc8125784435c378d21063a61185b36eb8bb2e4fa68c918c305054e5c73b
---

# [PlayableGraph](Playables.PlayableGraph.md).Create

## Declaration

```csharp
public static Playables.PlayableGraph Create();
```

## Declaration

```csharp
public static Playables.PlayableGraph Create(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the graph. |

### Returns

**PlayableGraph**
The newly created [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates a [PlayableGraph](Playables.PlayableGraph.md).

The [PlayableGraph](Playables.PlayableGraph.md) is created without a [Playable](Playables.Playable.md) and a [PlayableOutput](Playables.PlayableOutput.md).  
  
The `name` is optional but it can help when using editor tools, like the GraphVisualizer.
