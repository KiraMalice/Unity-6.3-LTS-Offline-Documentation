---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Sampler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Sampler.html"
source_sha256: 80e28823c50b2cefa45f64ff4636a4f7ca93fbb858b1ce96359d572e6b91a5ff
---

# Sampler

class in
UnityEngine.Profiling

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides control over a CPU Profiler label.

Sampler is a counter which produces timings information you can see in [CPU Profiler](../Manual/ProfilerCPU.md).
Use this class to get information about built-in or custom Profiler label.  
  
Additional resources: [Sampler.Get](Profiling.Sampler.Get.md), [CustomSampler](Profiling.CustomSampler.md), [CPU Usage Profiler](../Manual/ProfilerCPU.md).

### Properties

| Property | Description |
| --- | --- |
| [isValid](Profiling.Sampler-isValid.md) | Returns true if Sampler is valid. (Read Only) |
| [name](Profiling.Sampler-name.md) | Sampler name. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [GetRecorder](Profiling.Sampler.GetRecorder.md) | Returns Recorder associated with the Sampler. |

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Profiling.Sampler.Get.md) | Returns Sampler object for the specific CPU Profiler label. |
| [GetNames](Profiling.Sampler.GetNames.md) | Returns number and names of all registered Profiler labels. |
