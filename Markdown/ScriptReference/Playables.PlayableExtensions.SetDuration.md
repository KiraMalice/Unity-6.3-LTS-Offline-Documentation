---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetDuration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetDuration.html"
source_sha256: 906707eaf28b3a701e3d9919396a19677a4ca3d239dc4e8344783ef92e8056de
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetDuration

## Declaration

```csharp
public static void SetDuration(U playable,
double value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | The new duration in seconds, must be a positive value. |

### Description

Changes the duration of the [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
