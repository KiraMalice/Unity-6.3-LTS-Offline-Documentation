---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobForExtensions.RunByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobForExtensions.RunByRef.html"
source_sha256: c8a18084f0a9bb3dfe585d4b59a1e0a6792acac8a63982bf676709c483312068
---

# [IJobForExtensions](Unity.Jobs.IJobForExtensions.md).RunByRef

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

This variant passes the job struct by reference instead of by value, which can be faster than [IJobForExtensions.Run](Unity.Jobs.IJobForExtensions.Run.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.  
  
While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobForExtensions.ScheduleByRef](Unity.Jobs.IJobForExtensions.ScheduleByRef.md).  
  
Additional resources: [IJobFor](Unity.Jobs.IJobFor.md).
