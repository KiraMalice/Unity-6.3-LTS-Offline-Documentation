---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.ProcessFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.ProcessFrame.html"
source_sha256: d438e2bf76306ba11680206f9168bd1bb74e3d80c7e1581b326c57a0b352df53
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).ProcessFrame

## Declaration

```csharp
public void ProcessFrame(Playables.Playable playable,
Playables.FrameData info,
object playerData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |
| info | A [FrameData](Playables.FrameData.md) structure that contains information about the current frame context. |
| playerData | The user data of the [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md) that initiated the process pass. |

### Description

This function is called during the ProcessFrame phase of the [PlayableGraph](Playables.PlayableGraph.md).

ProcessFrame is the stage at which your Playable does its work.  
  
This method is called for each frame when a Playable plays and is connected, directly or indirectly, to a [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md).
