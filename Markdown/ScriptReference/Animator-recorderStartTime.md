---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-recorderStartTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-recorderStartTime.html"
source_sha256: 526b9efcc9f30761db8bb3d275f0a738a5908aab9b119eef5b9c28444750e1cd
---

# [Animator](Animator.md).recorderStartTime

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float recorderStartTime;
```

### Description

Start time of the first frame of the buffer relative to the frame at which [StartRecording](Animator.StartRecording.md) was called.

For example, if we started recording at frame 10, and the buffer is 5 frames long.
If the buffer is not initialized ([StartRecording](Animator.StartRecording.md) is not called), the value of this property will be -1.  
  
Additional resources: [recorderStopTime](Animator-recorderStopTime.md).
