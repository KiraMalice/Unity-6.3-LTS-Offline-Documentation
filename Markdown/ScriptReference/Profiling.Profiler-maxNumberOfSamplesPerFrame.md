---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler-maxNumberOfSamplesPerFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler-maxNumberOfSamplesPerFrame.html"
source_sha256: 20c1b9d1ba5d8c337bfa779f39451a95ad7433ae2d9adee624886e998061ba42
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).maxNumberOfSamplesPerFrame

## Declaration

```csharp
Obsolete 

public static int maxNumberOfSamplesPerFrame;
```

### Description

Resize the profiler sample buffers to allow the desired amount of samples per thread.

If the Scene is very complex, the number of samples recorded for one frame can surpass the reserved number of samples.
The preallocated buffers can then be resized using this API. If dynamic resizing is
desired, set this value to -1. This will allow the profiler to increase memory
to not skip frames.  
  
The default value for [maxNumberOfSamplesPerFrame](Profiling.Profiler-maxNumberOfSamplesPerFrame.md) is 512K samples per thread. The maximum
value is 8M samples per thread unless -1 is assigned.
