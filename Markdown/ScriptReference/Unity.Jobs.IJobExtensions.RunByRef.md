---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobExtensions.RunByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobExtensions.RunByRef.html"
source_sha256: 40321cf18dfde866d5d92939004332a6caf13e2226fd1624f4bf4a6096b72789
---

# [IJobExtensions](Unity.Jobs.IJobExtensions.md).RunByRef

## Declaration

```csharp
public static void RunByRef(ref T jobData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job and data to run. |

### Description

Performs the job's Execute method immediately on the main thread.

This variant passes the job struct by reference instead of by value, which can be faster than [IJobExtensions.Run](Unity.Jobs.IJobExtensions.Run.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.  
  
While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobExtensions.ScheduleByRef](Unity.Jobs.IJobExtensions.ScheduleByRef.md).  
  
Additional resources: [IJob](Unity.Jobs.IJob.md).
