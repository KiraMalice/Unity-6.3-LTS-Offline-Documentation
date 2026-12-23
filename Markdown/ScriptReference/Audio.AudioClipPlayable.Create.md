---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioClipPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioClipPlayable.Create.html"
source_sha256: 28d273d4be18770e21b3ec0f2d6b7a6f302159de8cd99b12cb43a3144b622843
---

# [AudioClipPlayable](Audio.AudioClipPlayable.md).Create

## Declaration

```csharp
public static Audio.AudioClipPlayable Create(Playables.PlayableGraph graph,
AudioClip clip,
bool looping);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) that will contain the new [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md). |
| clip | The [AudioClip](AudioClip.md) that will be added in the [PlayableGraph](Playables.PlayableGraph.md). |
| looping | True if the clip should loop, false otherwise. |

### Returns

**AudioClipPlayable**
A [AudioClipPlayable](Audio.AudioClipPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AudioClipPlayable](Audio.AudioClipPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
