---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount.html"
source_sha256: eb2eec4d372932bc8a7ecbad0af77e330a8ca6f4c4bf3b74c4b051b4582d4eb7
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ThreadIndexCount

## Declaration

```csharp
public static int ThreadIndexCount;
```

### Description

Gets the maximum number of job workers that can work on a job at the same time.

The job system creates a number of job worker threads no greater than the number of logical CPU cores for the platform. However, because arbitrary
threads can execute jobs via work stealing, the job system allocates extra workers which act as temporary job worker threads. JobsUtility.ThreadIndexCount represents the
maximum number of job worker threads plus the temporary workers that the job system uses. As such, this value is useful to allocate buffers which should be subdivided evenly
between job workers because [JobsUtility.ThreadIndex](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndex.md) and Unity.Collections.LowLevel.Unsafe.NativeSetThreadIndex never return a value greater
than JobsUtility.ThreadIndexCount.
