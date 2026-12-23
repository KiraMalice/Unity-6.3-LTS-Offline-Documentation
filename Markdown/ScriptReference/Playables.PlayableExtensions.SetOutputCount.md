---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetOutputCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetOutputCount.html"
source_sha256: cda26f0696ec23c0c8969c38c44160bc1e0805040f826520acff1c9a50bed832
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetOutputCount

## Declaration

```csharp
public static void SetOutputCount(U playable,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Description

Changes the number of outputs supported by the [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
