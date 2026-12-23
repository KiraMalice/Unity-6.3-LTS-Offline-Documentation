---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobExtensions.Run.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobExtensions.Run.html"
source_sha256: 32ba703d873a252a78f803f94e31b6d50ff3110435725d6aa1b0ed5421f219ee
---

# [IJobExtensions](Unity.Jobs.IJobExtensions.md).Run

## Declaration

```csharp
public static void Run(T jobData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job and data to run. |

### Description

Performs the job's Execute method immediately on the same thread.

While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobExtensions.ScheduleByRef](Unity.Jobs.IJobExtensions.ScheduleByRef.md).  
  
For large job structs, use [IJobExtensions.RunByRef](Unity.Jobs.IJobExtensions.RunByRef.md) to avoid any large pass-by-values.  
  
Additional resources: [IJob](Unity.Jobs.IJob.md).
