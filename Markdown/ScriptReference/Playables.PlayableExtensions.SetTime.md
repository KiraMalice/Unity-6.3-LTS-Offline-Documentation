---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetTime.html"
source_sha256: 0dddea89436015b8f3f0044613f922013208066ed4e55c697eabab22d9f54721
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetTime

## Declaration

```csharp
public static void SetTime(U playable,
double value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | The current time in seconds. |

### Description

Changes the current local time of the [Playable](Playables.Playable.md).

Use this method to override the next PlayableGraph evaluation of the current time.   
Normally, the PlayableGraph updates the current time between Update and LateUpdate (see [Execution Order](../Manual/ExecutionOrder.md)).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
