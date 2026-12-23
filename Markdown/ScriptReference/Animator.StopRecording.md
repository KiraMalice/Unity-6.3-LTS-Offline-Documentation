---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.StopRecording.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.StopRecording.html"
source_sha256: c278db3c5bcdac5abc69efbee5a45cabcbb1c47e356e38149d3bb9f3e97d2948
---

# [Animator](Animator.md).StopRecording

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void StopRecording();
```

### Description

Stops animator record mode.

A call to [StopRecording](Animator.StopRecording.md) will lock the recording buffer's contents in its current state. The data get saved for subsequent playback with [StartPlayback](Animator.StartPlayback.md).
Additional resources: [StartRecording](Animator.StartRecording.md), [recorderStartTime](Animator-recorderStartTime.md), [recorderStopTime](Animator-recorderStopTime.md), [StartPlayback](Animator.StartPlayback.md), [StopPlayback](Animator.StopPlayback.md), [playbackTime](Animator-playbackTime.md).
