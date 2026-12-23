---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobExtensions.Schedule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobExtensions.Schedule.html"
source_sha256: 347406425a616b654e380e0ce8f94f5c756e4ab9294650d4f099cc913e1e8644
---

# [IJobExtensions](Unity.Jobs.IJobExtensions.md).Schedule

## Declaration

```csharp
public static Unity.Jobs.JobHandle Schedule(T jobData,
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

For large job structs, use [IJobExtensions.ScheduleByRef](Unity.Jobs.IJobExtensions.ScheduleByRef.md) to avoid any large pass-by-values.
Additional resources: [IJob](Unity.Jobs.IJob.md).
