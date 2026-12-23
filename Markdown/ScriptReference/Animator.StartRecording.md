---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.StartRecording.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.StartRecording.html"
source_sha256: 0493197aeee62c8a7830e13325c92f389775e1b0bac0d923d4194f72409e9b14
---

# [Animator](Animator.md).StartRecording

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void StartRecording(int frameCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| frameCount | The number of frames (updates) that will be recorded. If frameCount is 0, the recording will continue until the user calls [StopRecording](Animator.StopRecording.md). The maximum value for frameCount is 10000. |

### Description

Sets the animator in recording mode, and allocates a circular buffer of size *frameCount*.

After this call, the recorder starts collecting up to *frameCount* frames in the buffer. Note it is not possible to start playback until a call to [StopRecording](Animator.StopRecording.md) is made.
Additional resources: [StopRecording](Animator.StopRecording.md), [recorderStartTime](Animator-recorderStartTime.md), [recorderStopTime](Animator-recorderStopTime.md), [StartPlayback](Animator.StartPlayback.md), [StopPlayback](Animator.StopPlayback.md), [playbackTime](Animator-playbackTime.md).
