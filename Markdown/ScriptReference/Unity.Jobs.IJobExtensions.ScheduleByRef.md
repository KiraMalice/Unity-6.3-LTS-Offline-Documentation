---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobExtensions.ScheduleByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobExtensions.ScheduleByRef.html"
source_sha256: aacc8db586fca1b4415219b2a95b20f8c19746c803b5f586bacb41f7143f2695
---

# [IJobExtensions](Unity.Jobs.IJobExtensions.md).ScheduleByRef

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleByRef(ref T jobData,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job and data to schedule. |
| dependsOn | The dependency of the job. Dependencies ensure that a job executes on worker threads after the dependency has completed execution, and that two jobs reading or writing to same data do not run in parallel. |

### Returns

**JobHandle**
The handle identifying the scheduled job, which you can use as a dependency for a later job or to ensure completion on the main thread.

### Description

Schedules the job for execution on a worker thread.

This variant passes the job struct by reference instead of by value, which can be faster than [IJobExtensions.Schedule](Unity.Jobs.IJobExtensions.Schedule.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.
Additional resources: [IJob](Unity.Jobs.IJob.md).
