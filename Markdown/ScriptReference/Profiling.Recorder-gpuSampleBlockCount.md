---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder-gpuSampleBlockCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder-gpuSampleBlockCount.html"
source_sha256: 3bae7e856f7bed2fb7f79e547036448df7face6bc9d4646dc736297e9620990e
---

# [Recorder](Profiling.Recorder.md).gpuSampleBlockCount

## Declaration

```csharp
public int gpuSampleBlockCount;
```

### Description

Gets the number of Begin/End time pairs that the GPU executed during a frame. The Recorder has a three frame delay so this gives the timings for the frame that was three frames before the one that you access this property on. (Read Only).

This represents the number of complete, or running, GPU profiling block during the frame.
