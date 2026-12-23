---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-playbackTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-playbackTime.html"
source_sha256: c71590c7c4a01b284c77193c7775a1483ca3b617e53f978c376e7bbe1b16c1f6
---

# [Animator](Animator.md).playbackTime

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float playbackTime;
```

### Description

Sets the playback position in the recording buffer.

When in playback mode (see [StartPlayback](Animator.StartPlayback.md)), this value is used for controlling the current playback position in the buffer (in seconds). The value can range between [recorderStartTime](Animator-recorderStartTime.md) and [recorderStopTime](Animator-recorderStopTime.md)
Additional resources: [StartPlayback](Animator.StartPlayback.md), [StopPlayback](Animator.StopPlayback.md).
