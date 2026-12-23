---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetPlayState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetPlayState.html"
source_sha256: 784d9f3584ce491642d4ffb299af95182bf008e7cf7fd41f4a78e392e294ada5
---

**Method group is Obsolete**

# [PlayableExtensions](Playables.PlayableExtensions.md).SetPlayState

## Declaration

```csharp
Obsolete 


public static void SetPlayState(U playable,
Playables.PlayState value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | The new PlayState. |

### Description

Changes the current PlayState of the [Playable](Playables.Playable.md).

PlayState.Playing: The local time of this [Playable](Playables.Playable.md) will be updated during the evaluation of the [PlayableGraph](Playables.PlayableGraph.md).

PlayState.Paused: The local time of this [Playable](Playables.Playable.md) will not be updated during the evaluation of the [PlayableGraph](Playables.PlayableGraph.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
