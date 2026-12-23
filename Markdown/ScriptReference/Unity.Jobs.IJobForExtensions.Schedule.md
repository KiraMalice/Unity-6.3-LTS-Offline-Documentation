---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobForExtensions.Schedule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobForExtensions.Schedule.html"
source_sha256: 0784e1b15611d048d202b7d3b0798c727fc65e8382f9b84c90240adf5d4342d8
---

# [IJobForExtensions](Unity.Jobs.IJobForExtensions.md).Schedule

## Declaration

```csharp
public static Unity.Jobs.JobHandle Schedule(T jobData,
int arrayLength,
Unity.Jobs.JobHandle dependency);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job and data to schedule. |
| arrayLength | This job's Execute method will be called this many times, with its index argument ranging from 0 to (arrayLength - 1). Typically, this corresponds to the length of an array or array-like container passed in the job struct, but this is not necessarily the case. |
| dependency | The [JobHandle](Unity.Jobs.JobHandle.md) of the job's dependency. You can use dependencies to make sure that a job executes on worker threads after the dependency has completed execution and two jobs that read or write to same data don't run in parallel. |

### Returns

**JobHandle**
The [JobHandle](Unity.Jobs.JobHandle.md) of the scheduled job. You can use the `JobHandle` as a dependency for a later job or to make sure that the job
completes on the main thread.

### Description

Schedules the job for execution on a worker thread.

For large job structs, use [IJobForExtensions.ScheduleByRef](Unity.Jobs.IJobForExtensions.ScheduleByRef.md) to avoid any large pass-by-values.  
  
This variant processes all loop elements in a single worker thread. To distribute the work across multiple worker threads, use [IJobForExtensions.ScheduleParallelByRef](Unity.Jobs.IJobForExtensions.ScheduleParallelByRef.md).  
  
Additional resources: [IJobFor](Unity.Jobs.IJobFor.md).
