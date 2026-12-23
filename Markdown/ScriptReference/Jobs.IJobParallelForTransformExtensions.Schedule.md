---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.IJobParallelForTransformExtensions.Schedule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.IJobParallelForTransformExtensions.Schedule.html"
source_sha256: 09c6ceb8f2c8cd8f0cb323cb0a3ec0df00396d22ef33c3a9497284f23240362a
---

# [IJobParallelForTransformExtensions](Jobs.IJobParallelForTransformExtensions.md).Schedule

## Declaration

```csharp
public static Unity.Jobs.JobHandle Schedule(T jobData,
Jobs.TransformAccessArray transforms,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job to schedule. |
| transforms | The [TransformAccessArray](Jobs.TransformAccessArray.md) to run the job on. |
| dependsOn | A JobHandle containing any jobs that must finish executing before this job begins. You can combine multiple jobs with [JobHandle.CombineDependencies](Unity.Jobs.JobHandle.CombineDependencies.md). Use dependencies to ensure that two jobs that read or write to the same data don't run in parallel. |

### Returns

**JobHandle**
The handle identifying the scheduled job, which you can use as a dependency for a later job or to ensure completion on the main thread.

### Description

Schedules an [IJobParallelForTransform](Jobs.IJobParallelForTransform.md) job with read-write access to the transform data.

To avoid race conditions, this scheduling mode sorts the input transforms by hierarchy. Transforms with a shared root object are always processed on the same thread, though the order of processing within each hierarchy is undefined. Invalid transforms in the input [TransformAccessArray](Jobs.TransformAccessArray.md) are identified during the sorting stage and will not be passed to IJobParallelForTransform.Execute(), so jobs can safely assume that all [TransformAccess](Jobs.TransformAccess.md) instances are valid when this scheduling mode is used.  
  
If read-only access to transform data is sufficient, use [IJobParallelForTransformExtensions.ScheduleReadOnlyByRef](Jobs.IJobParallelForTransformExtensions.ScheduleReadOnlyByRef.md) instead.  
  
For large job structs, use [IJobParallelForTransformExtensions.ScheduleByRef](Jobs.IJobParallelForTransformExtensions.ScheduleByRef.md) to avoid any large pass-by-values.
