---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.IsValid.html"
source_sha256: c07ca6228d120a5ca4d48fbe3e6580239661e7c4f41a4a6f01557d62c7d86771
---

# [PlayableExtensions](Playables.PlayableExtensions.md).IsValid

## Declaration

```csharp
public static bool IsValid(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**bool**
True if the [Playable](Playables.Playable.md) is properly constructed by the [PlayableGraph](Playables.PlayableGraph.md) and has not been destroyed, false otherwise.

### Description

Returns the vality of the current [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
