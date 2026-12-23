---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-enableOpenGLProfilerGPURecorders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-enableOpenGLProfilerGPURecorders.html"
source_sha256: f5ad611aea470b4be7629028838f67af9259a9ce3db4f2cd5761ca6e4298378f
---

# [PlayerSettings](PlayerSettings.md).enableOpenGLProfilerGPURecorders

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool enableOpenGLProfilerGPURecorders;
```

### Description

Enable [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md) usage to record GPU timings when rendering with OpenGL.

Always enabled with other rendering APIs. Optional on OpenGL due to potential incompatibility with the GPU Profiler and, on versions prior to 2022.1, Frame Timing Stats.
