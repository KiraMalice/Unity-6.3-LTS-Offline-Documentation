---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobParallelForExtensions.RunByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobParallelForExtensions.RunByRef.html"
source_sha256: de918376a96f30ff653315ccd10cafd73496f2fa4933d35794586981fe87a76f
---

# [IJobParallelForExtensions](Unity.Jobs.IJobParallelForExtensions.md).RunByRef

## Declaration

```csharp
public static void RunByRef(ref T jobData,
int arrayLength);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job and data to execute. |
| arrayLength | This job's Execute method will be called this many times, with its index argument ranging from 0 to (arrayLength - 1). Typically, this corresponds to the length of an array or array-like container passed in the job struct, but this is not necessarily the case. |

### Description

Performs the job's Execute method immediately on the same thread.

This variant passes the job struct by reference instead of by value, which can be faster than [IJobParallelForExtensions.Run](Unity.Jobs.IJobParallelForExtensions.Run.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.  
  
While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobParallelForExtensions.ScheduleByRef](Unity.Jobs.IJobParallelForExtensions.ScheduleByRef.md).  
  
Additional resources: [IJobParallelFor](Unity.Jobs.IJobParallelFor.md).
