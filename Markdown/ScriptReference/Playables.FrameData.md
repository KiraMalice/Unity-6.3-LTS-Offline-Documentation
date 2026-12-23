---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.FrameData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.FrameData.html"
source_sha256: bee4f8f3938ce5f35e705bb34758a2f88926f09d3d70cb8d10db5305de6c737c
---

# FrameData

struct in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This structure contains the frame information a [Playable](Playables.Playable.md) receives in Playable.PrepareFrame.

### Properties

| Property | Description |
| --- | --- |
| [deltaTime](Playables.FrameData-deltaTime.md) | The interval between this frame and the preceding frame. The interval is unscaled and expressed in seconds. |
| [effectiveParentSpeed](Playables.FrameData-effectiveParentSpeed.md) | The accumulated speed of the parent Playable during the PlayableGraph traversal. |
| [effectivePlayState](Playables.FrameData-effectivePlayState.md) | The accumulated play state of this playable. |
| [effectiveSpeed](Playables.FrameData-effectiveSpeed.md) | The accumulated speed of the Playable during the PlayableGraph traversal. |
| [effectiveWeight](Playables.FrameData-effectiveWeight.md) | The accumulated weight of the Playable during the PlayableGraph traversal. |
| [evaluationType](Playables.FrameData-evaluationType.md) | Indicates the type of evaluation that caused PlayableGraph.PrepareFrame to be called. |
| [frameId](Playables.FrameData-frameId.md) | The current frame identifier. |
| [output](Playables.FrameData-output.md) | The PlayableOutput that initiated this graph traversal. |
| [seekOccurred](Playables.FrameData-seekOccurred.md) | Indicates that the local time was explicitly set. |
| [timeHeld](Playables.FrameData-timeHeld.md) | Indicates the local time did not advance because it has reached the duration and the extrapolation mode is set to Hold. |
| [timeLooped](Playables.FrameData-timeLooped.md) | Indicates the local time wrapped because it has reached the duration and the extrapolation mode is set to Loop. |
| [weight](Playables.FrameData-weight.md) | The weight of the current Playable. |
