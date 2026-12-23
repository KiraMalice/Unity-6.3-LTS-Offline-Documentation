---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.OnBehaviourPause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.OnBehaviourPause.html"
source_sha256: e5cd01e7b7ba219422880d75f7a85fd15138861b1db2c86c4c47b8cd28325cf4
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).OnBehaviourPause

## Declaration

```csharp
public void OnBehaviourPause(Playables.Playable playable,
Playables.FrameData info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |
| info | A [FrameData](Playables.FrameData.md) structure that contains information about the current frame context. |

### Description

This method is invoked when one of the following situations occurs:
  
  
The effective play state during traversal is changed to [PlayState.Paused](Playables.PlayState.Paused.md). This state is indicated by [FrameData.effectivePlayState](Playables.FrameData-effectivePlayState.md).  
  
The [PlayableGraph](Playables.PlayableGraph.md) is stopped while the playable play state is Playing. This state is indicated by [PlayableGraph.IsPlaying](Playables.PlayableGraph.IsPlaying.md) returning true.
