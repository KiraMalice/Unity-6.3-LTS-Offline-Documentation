---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.SamplePlayableGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.SamplePlayableGraph.html"
source_sha256: c535ef43dbbc97365f5e331900caf2af634d493c9959bbb88be3681345f3f7f7
---

# [AnimationMode](AnimationMode.md).SamplePlayableGraph(GameObject,PlayableGraph,int,float)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) to sample. |
| index | The output index to sample in the Playable Graph. |
| time | The time at which to sample. |

### Description

Samples the specified output index of a [PlayableGraph](Playables.PlayableGraph.md) and also records modified properties when in Animation mode.

To successfully use this method, [BeginSampling](AnimationMode.BeginSampling.md) must be called before this method and [EndSampling](AnimationMode.EndSampling.md) must be called after. If a property is no longer sampled (for example, through [SampleAnimationClip](AnimationMode.SampleAnimationClip.md), [SamplePlayableGraph](AnimationMode.SamplePlayableGraph.md), or [AddPropertyModification](AnimationMode.AddPropertyModification.md)), the property reverts to its original value when [EndSampling](AnimationMode.EndSampling.md) is called.
