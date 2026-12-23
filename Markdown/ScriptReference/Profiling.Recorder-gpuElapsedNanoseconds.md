---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder-gpuElapsedNanoseconds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder-gpuElapsedNanoseconds.html"
source_sha256: 261ed0c3b49851695c3bfb85f65512d8ec45acf0bda9002bb270f3aa63a35a05
---

# [Recorder](Profiling.Recorder.md).gpuElapsedNanoseconds

## Declaration

```csharp
public long gpuElapsedNanoseconds;
```

### Description

Gets the accumulated GPU time, in nanoseconds, for a frame. The Recorder has a three frame delay so this gives the timings for the frame that was three frames before the one that you access this property on. (Read Only).

To get valid timings, the platform must support the GPU Recorder. To check this, use [SystemInfo.supportsGpuRecorder](SystemInfo-supportsGpuRecorder.md).
