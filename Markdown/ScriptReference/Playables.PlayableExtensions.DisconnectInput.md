---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.DisconnectInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.DisconnectInput.html"
source_sha256: 234dae7c650e811a2bc237c3767e377b5c61b65f977cab86d8a72c0396b7878c
---

# [PlayableExtensions](Playables.PlayableExtensions.md).DisconnectInput

## Declaration

```csharp
public static void DisconnectInput(U playable,
int inputPort);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| inputPort | The input port index. |

### Description

Disconnect the input port of a [Playable](Playables.Playable.md).

This method is a simple helper on top of [PlayableGraph.Disconnect](Playables.PlayableGraph.Disconnect.md).  
  
 Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
