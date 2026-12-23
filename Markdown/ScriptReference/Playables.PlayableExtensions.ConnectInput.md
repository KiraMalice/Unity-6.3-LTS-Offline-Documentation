---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.ConnectInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.ConnectInput.html"
source_sha256: 8f66f6bf824355aebe44b7d85ea0e898844ec9a54b4f78d091c3d55d9c04e340
---

# [PlayableExtensions](Playables.PlayableExtensions.md).ConnectInput

## Declaration

```csharp
public static void ConnectInput(U playable,
int inputIndex,
V sourcePlayable,
int sourceOutputIndex);
```

## Declaration

```csharp
public static void ConnectInput(U playable,
int inputIndex,
V sourcePlayable,
int sourceOutputIndex,
float weight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| inputIndex | The input port index. |
| sourcePlayable | The [Playable](Playables.Playable.md) to connect to. |
| sourceOutputIndex | The output port of the [Playable](Playables.Playable.md). |
| weight | The weight of the input port. |

### Description

Connect the output port of a [Playable](Playables.Playable.md) to one of the input ports.

This method is a simple helper on top of [PlayableGraph.Connect](Playables.PlayableGraph.Connect.md).  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
