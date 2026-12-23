---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-recorderStopTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-recorderStopTime.html"
source_sha256: 6d883eea1559177c70130a3660a5fbfa4cc16ea18e550d8e9f1b9690ba2001d2
---

# [Animator](Animator.md).recorderStopTime

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float recorderStopTime;
```

### Description

End time of the recorded clip relative to when [StartRecording](Animator.StartRecording.md) was called.

For example, if we started recording at second 10, and ended recording at second 15, then this will have a value of 5.
If the buffer is not initialized ([StartRecording](Animator.StartRecording.md) is not called), the value of this property will be -1.
Additional resources: [recorderStartTime](Animator-recorderStartTime.md).
