---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetInputWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetInputWeight.html"
source_sha256: 58b4ca8e3499c1c3906490a12725299901a2144b72387db803696fe840d43143
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetInputWeight

## Declaration

```csharp
public static float GetInputWeight(U playable,
int inputIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| inputIndex | The port index. |

### Returns

**float**
The current weight of the connected [Playable](Playables.Playable.md).

### Description

Returns the weight of the [Playable](Playables.Playable.md) connected at the given input port index.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
