---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.AnimationPlayableUtilities.PlayMixer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.AnimationPlayableUtilities.PlayMixer.html"
source_sha256: 50ea98907eb74f78933c6aec960c5d33ffb70166e63102eea36b5230ed020d68
---

# [AnimationPlayableUtilities](Playables.AnimationPlayableUtilities.md).PlayMixer

## Declaration

```csharp
public static Animations.AnimationMixerPlayable PlayMixer(Animator animator,
int inputCount,
out Playables.PlayableGraph graph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | Target Animator. |
| inputCount | The input count for the [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md). |
| graph | The created [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**AnimationMixerPlayable**
A handle to the newly-created [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md).

### Description

Creates a [PlayableGraph](Playables.PlayableGraph.md) to be played on the given Animator. An [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md) is also created.
