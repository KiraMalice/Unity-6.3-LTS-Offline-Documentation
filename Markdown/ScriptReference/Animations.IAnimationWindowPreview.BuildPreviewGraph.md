---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IAnimationWindowPreview.BuildPreviewGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IAnimationWindowPreview.BuildPreviewGraph.html"
source_sha256: f03e44feca6c2b6ce2aca6f1c9f1774b712f2906da806c7f546a44b104d852f7
---

# [IAnimationWindowPreview](Animations.IAnimationWindowPreview.md).BuildPreviewGraph

## Declaration

```csharp
public Playables.Playable BuildPreviewGraph(Playables.PlayableGraph graph,
Playables.Playable inputPlayable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The Animation window [PlayableGraph](Playables.PlayableGraph.md). |
| inputPlayable | Current root of the [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**Playable**
Returns the new root of the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Appends custom [Playable](Playables.Playable.md) nodes to the Animation window [PlayableGraph](Playables.PlayableGraph.md).

The Animation window calls this function when it samples an [AnimationClip](AnimationClip.md) for the first time.  
**Note:** This does not support legacy Animation clips.
