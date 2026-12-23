---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobForExtensions.ScheduleByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobForExtensions.ScheduleByRef.html"
source_sha256: 2fd519977cfd24b2b4be154ddef578803551984142814478d1c6710de962cd21
---

# [IJobForExtensions](Unity.Jobs.IJobForExtensions.md).ScheduleByRef

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleByRef(ref T jobData,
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

This variant passes the job struct by reference instead of by value, which can be faster than [IJobForExtensions.Schedule](Unity.Jobs.IJobForExtensions.Schedule.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.  
  
This variant processes all loop elements in a single worker thread. To distribute the work across multiple worker threads, use [IJobForExtensions.ScheduleParallelByRef](Unity.Jobs.IJobForExtensions.ScheduleParallelByRef.md).  
  
Additional resources: [IJobFor](Unity.Jobs.IJobFor.md).
