---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.IJobParallelForTransformExtensions.ScheduleReadOnlyByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.IJobParallelForTransformExtensions.ScheduleReadOnlyByRef.html"
source_sha256: 659a1db2b56938c474af7d61ee48f0be13a43ffecc7b430b424b8e0d5cd648f7
---

# [IJobParallelForTransformExtensions](Jobs.IJobParallelForTransformExtensions.md).ScheduleReadOnlyByRef

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleReadOnlyByRef(ref T jobData,
Jobs.TransformAccessArray transforms,
int batchSize,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The job to schedule. |
| transforms | The [TransformAccessArray](Jobs.TransformAccessArray.md) to run the job on. |
| batchSize | Granularity in which workstealing is performed. For example, a value of 32 means the job queue will steal 32 iterations and then perform them in an efficient inner loop. |
| dependsOn | A JobHandle containing any jobs that must finish executing before this job begins. You can combine multiple jobs with [JobHandle.CombineDependencies](Unity.Jobs.JobHandle.CombineDependencies.md). Use dependencies to ensure that two jobs that read or write to the same data don't run in parallel. |

### Returns

**JobHandle**
The handle identifying the scheduled job., which you can use as a dependency for a later job or to ensure completion on the main thread.

### Description

Schedules an [IJobParallelForTransform](Jobs.IJobParallelForTransform.md) job with read-only access to the transform data.

This method assumes the job only requires read-only access to the transform data, and skips any sorting or filtering of the input transforms which would otherwise be necessary for safety purposes. One important consequence is that any null, deleted, or invalid Transforms in the input [TransformAccessArray](Jobs.TransformAccessArray.md) will not be filtered out, and are still passed to worker threads for processing. Jobs that use this scheduling mode should therefore use [TransformAccess.isValid](Jobs.TransformAccess-isValid.md) to check whether a specific transform instance is valid before processing its data.  
  
This variant passes the job struct by reference instead of by value, which can be faster than [IJobParallelForTransformExtensions.ScheduleReadOnly](Jobs.IJobParallelForTransformExtensions.ScheduleReadOnly.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.
