---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioPlayableOutput.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioPlayableOutput.Create.html"
source_sha256: 04d56c1b994fbc89e76b16319ab82b32984ae40100a9b91370948de2d127f020
---

# [AudioPlayableOutput](Audio.AudioPlayableOutput.md).Create

## Declaration

```csharp
public static Audio.AudioPlayableOutput Create(Playables.PlayableGraph graph,
string name,
AudioSource target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) that will contain the [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md). |
| name | The name of the output. |
| target | The [AudioSource](AudioSource.md) that will play the [AudioPlayableOutput](Audio.AudioPlayableOutput.md) source [Playable](Playables.Playable.md). |

### Returns

**AudioPlayableOutput**
A new [AudioPlayableOutput](Audio.AudioPlayableOutput.md) attached to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AudioPlayableOutput](Audio.AudioPlayableOutput.md) in the [PlayableGraph](Playables.PlayableGraph.md).

The [AudioSource](AudioSource.md) plays the source [Playable](Playables.Playable.md) of the [AudioPlayableOutput](Audio.AudioPlayableOutput.md). This source Playable can be set with SetSourcePlayable.
