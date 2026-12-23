---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IAnimationWindowPreview.UpdatePreviewGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IAnimationWindowPreview.UpdatePreviewGraph.html"
source_sha256: 6096486b22350938b46606097d66787de271b40bee8d2959dab28eb1a6f78505
---

# [IAnimationWindowPreview](Animations.IAnimationWindowPreview.md).UpdatePreviewGraph

## Declaration

```csharp
public void UpdatePreviewGraph(Playables.PlayableGraph graph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The Animation window [PlayableGraph](Playables.PlayableGraph.md). |

### Description

Notification callback when the Animation Window updates its [PlayableGraph](Playables.PlayableGraph.md) before sampling an [AnimationClip](AnimationClip.md).

The Animation window calls this function before sampling an [AnimationClip](AnimationClip.md).  
**Note:** This does not support legacy Animation clips.
