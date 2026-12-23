---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.OnBehaviourPlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.OnBehaviourPlay.html"
source_sha256: db08a14ac6889ad5f7cf6a5281b94d38985b1275e1088b12e51de1b3ccc90d76
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).OnBehaviourPlay

## Declaration

```csharp
public void OnBehaviourPlay(Playables.Playable playable,
Playables.FrameData info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |
| info | A [FrameData](Playables.FrameData.md) structure that contains information about the current frame context. |

### Description

This function is called when the [Playable](Playables.Playable.md) play state is changed to [PlayState.Playing](Playables.PlayState.Playing.md).
