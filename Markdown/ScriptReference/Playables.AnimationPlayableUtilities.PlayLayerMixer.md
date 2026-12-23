---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.AnimationPlayableUtilities.PlayLayerMixer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.AnimationPlayableUtilities.PlayLayerMixer.html"
source_sha256: 2ca18b59878208fbb3e8a630620b86e3f67413d07bcb8c7d64ab426e09608a26
---

# [AnimationPlayableUtilities](Playables.AnimationPlayableUtilities.md).PlayLayerMixer

## Declaration

```csharp
public static Animations.AnimationLayerMixerPlayable PlayLayerMixer(Animator animator,
int inputCount,
out Playables.PlayableGraph graph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | Target Animator. |
| inputCount | The input count for the [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md). Defines the number of layers. |
| graph | The created [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**AnimationLayerMixerPlayable**
A handle to the newly-created [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md).

### Description

Creates a [PlayableGraph](Playables.PlayableGraph.md) to be played on the given Animator. An [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md) is also created.
