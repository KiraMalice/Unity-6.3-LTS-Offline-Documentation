---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.AddInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.AddInput.html"
source_sha256: 2d17e377089797b9b4f7eac12af28979ffb313f440ad8f305b3bdd30e6b0fe5f
---

# [PlayableExtensions](Playables.PlayableExtensions.md).AddInput

## Declaration

```csharp
public static int AddInput(U playable,
V sourcePlayable,
int sourceOutputIndex,
float weight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| sourcePlayable | The [Playable](Playables.Playable.md) to connect to. |
| sourceOutputIndex | The output port of the [Playable](Playables.Playable.md). |
| weight | The weight of the created input port. |

### Returns

**int**
The index of the newly created input port.

### Description

Create a new input port and connect it to the output port of the given [Playable](Playables.Playable.md).

If several inputs are needed, it is better to use [SetInputCount](Playables.PlayableExtensions.SetInputCount.md) and [ConnectInput](Playables.PlayableExtensions.ConnectInput.md).  
This method is a mere helper on top of [PlayableGraph.Connect](Playables.PlayableGraph.Connect.md).  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
