---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetTime.html"
source_sha256: f2efcfb0d235f892dc4a1f9f59a448d648b55390a02c946aa7152aaf9f98cc43
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetTime

## Declaration

```csharp
public static double GetTime(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**double**
The current time in seconds.

### Description

Returns the current local time of the [Playable](Playables.Playable.md).

The PlayableGraph updates the current time between Update and LateUpdate (refer to [Order of execution for event functions](../Manual/execution-order.md)),   
unless SetTime is called since the last evaluation. In this case, the PlayableGraph will not automatically advance the time.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
