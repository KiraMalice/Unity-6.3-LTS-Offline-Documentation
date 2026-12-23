---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.Destroy.html"
source_sha256: 0f35095f26abfcb80dec66d79bb362518087e7f825b59a90647ff3ec8beb8b6d
---

# [PlayableExtensions](Playables.PlayableExtensions.md).Destroy

## Declaration

```csharp
public static void Destroy(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Description

Destroys the current [Playable](Playables.Playable.md).

NOTE: Any other Playables connected to the destroyed Playable's output ports will be orphaned; they will still exist in the [PlayableGraph](Playables.PlayableGraph.md), but will not be updated until they are connected to a graph branch that is connected to a [PlayableOutput](Playables.PlayableOutput.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
