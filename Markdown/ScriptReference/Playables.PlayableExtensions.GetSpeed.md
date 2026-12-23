---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetSpeed.html"
source_sha256: 3a690af88bfcdd571695bf9d58b7eb28afcb4d04cd8175da65ae32fadf0ac897
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetSpeed

## Declaration

```csharp
public static double GetSpeed(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**double**
The current speed.

### Description

Returns the speed multiplier that is applied to the the current [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
