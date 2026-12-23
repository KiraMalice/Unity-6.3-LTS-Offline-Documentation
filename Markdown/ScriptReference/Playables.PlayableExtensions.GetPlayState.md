---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetPlayState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetPlayState.html"
source_sha256: d886869b61a57c945cecee9817f3a1d43dfdb714dff2763ef1715c4d16557d7b
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetPlayState

## Declaration

```csharp
public static Playables.PlayState GetPlayState(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**PlayState**
The current PlayState of the [Playable](Playables.Playable.md).

### Description

Returns the current PlayState of the [Playable](Playables.Playable.md).

[PlayState.Playing](Playables.PlayState.Playing.md): The local time of this [Playable](Playables.Playable.md) will be updated during the evaluation of the [PlayableGraph](Playables.PlayableGraph.md).  
[PlayState.Paused](Playables.PlayState.Paused.md): The local time of this [Playable](Playables.Playable.md) will not be updated during the evaluation of the [PlayableGraph](Playables.PlayableGraph.md).  
PlayState.Delayed: The delay is elapsed during the evaluation of the [PlayableGraph](Playables.PlayableGraph.md), the [Playable](Playables.Playable.md) will not start as long as there is still a delay.  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
