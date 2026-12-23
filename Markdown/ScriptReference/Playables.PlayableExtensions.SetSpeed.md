---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetSpeed.html"
source_sha256: 29b32a919bba413be5976ed736fd6360abeb6556a27acdef42de4e7435345068
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetSpeed

## Declaration

```csharp
public static void SetSpeed(U playable,
double value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | The new speed. |

### Description

Changes the speed multiplier that is applied to the the current [Playable](Playables.Playable.md).

This affects the speed at which the local time is incremented when the [Playable](Playables.Playable.md) is playing.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
