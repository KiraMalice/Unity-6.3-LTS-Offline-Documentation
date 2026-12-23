---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobParallelForExtensions.Run.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobParallelForExtensions.Run.html"
source_sha256: a94f8bbe9482d3453a3675347ad9c613f34620e06a499ff9c40d5fc1839b2a97
---

# [IJobParallelForExtensions](Unity.Jobs.IJobParallelForExtensions.md).Run

## Declaration

```csharp
public static void Run(T jobData,
int arrayLength);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job and data to execute. |
| arrayLength | This job's Execute method will be called this many times, with its index argument ranging from 0 to (arrayLength - 1). Typically, this corresponds to the length of an array or array-like container passed in the job struct, but this is not necessarily the case. |

### Description

Performs the job's Execute method immediately on the same thread.

While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobParallelForExtensions.ScheduleByRef](Unity.Jobs.IJobParallelForExtensions.ScheduleByRef.md).  
  
For large job structs, use [IJobParallelForExtensions.RunByRef](Unity.Jobs.IJobParallelForExtensions.RunByRef.md) to avoid any large pass-by-values.  
  
Additional resources: [IJobParallelFor](Unity.Jobs.IJobParallelFor.md).
