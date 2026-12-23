---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobForExtensions.Run.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobForExtensions.Run.html"
source_sha256: 28d4f8ec608c2c856b507debc88f95720c5b672115edbefca0a08a1ff59e6f15
---

# [IJobForExtensions](Unity.Jobs.IJobForExtensions.md).Run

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

While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobForExtensions.ScheduleByRef](Unity.Jobs.IJobForExtensions.ScheduleByRef.md).  
  
For large job structs, use [IJobForExtensions.RunByRef](Unity.Jobs.IJobForExtensions.RunByRef.md) to avoid any large pass-by-values.  
  
Additional resources: [IJobFor](Unity.Jobs.IJobFor.md).
