---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetInputCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetInputCount.html"
source_sha256: 86999b479a69e500c6a643d73a029cd961dd92118ef714f19e911074515d5665
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetInputCount

## Declaration

```csharp
public static void SetInputCount(U playable,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Description

Changes the number of inputs supported by the [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
