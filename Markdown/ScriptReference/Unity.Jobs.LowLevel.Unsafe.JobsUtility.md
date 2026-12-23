---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.html"
source_sha256: 6ad428a6e11a486933e85b237ae9b3a7579f071b22d11e2449e6fb1d79fec1fb
---

# JobsUtility

class in
Unity.Jobs.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides methods for creating, running, and debugging jobs.

### Static Properties

| Property | Description |
| --- | --- |
| [CacheLineSize](Unity.Jobs.LowLevel.Unsafe.JobsUtility.CacheLineSize.md) | The size of a cache line. |
| [IsExecutingJob](Unity.Jobs.LowLevel.Unsafe.JobsUtility.IsExecutingJob.md) | Checks if this is in a job. |
| [JobCompilerEnabled](Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobCompilerEnabled.md) | Set whether to run jobs in Mono or Burst. |
| [JobDebuggerEnabled](Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobDebuggerEnabled.md) | Set whether to use the jobs debugger at runtime. |
| [JobWorkerCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerCount.md) | Current number of worker threads available to the Unity JobQueue. |
| [JobWorkerMaximumCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerMaximumCount.md) | Maximum number of worker threads available to the Unity JobQueue (Read Only). |
| [MaxJobThreadCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.MaxJobThreadCount.md) | The maximum number of job threads that the job system can create. |
| [ThreadIndex](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndex.md) | Gets the index for the current thread when executing a job, otherwise 0. |
| [ThreadIndexCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ThreadIndexCount.md) | Gets the maximum number of job workers that can work on a job at the same time. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateJobReflectionData](Unity.Jobs.LowLevel.Unsafe.JobsUtility.CreateJobReflectionData.md) | Creates job reflection data. |
| [GetJobRange](Unity.Jobs.LowLevel.Unsafe.JobsUtility.GetJobRange.md) | Gets the begin index and end index of a range. |
| [GetWorkStealingRange](Unity.Jobs.LowLevel.Unsafe.JobsUtility.GetWorkStealingRange.md) | Gets a work stealing range. |
| [PatchBufferMinMaxRanges](Unity.Jobs.LowLevel.Unsafe.JobsUtility.PatchBufferMinMaxRanges.md) | Injects debug checks for min and max ranges of a native array. |
| [ResetJobWorkerCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ResetJobWorkerCount.md) | Reset JobWorkerCount to the Unity adjusted value. |
| [Schedule](Unity.Jobs.LowLevel.Unsafe.JobsUtility.Schedule.md) | Schedules a single IJob. |
| [ScheduleParallelFor](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelFor.md) | Schedules a IJobParallelFor job. |
| [ScheduleParallelForDeferArraySize](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForDeferArraySize.md) | Schedules a IJobParallelFor job. |
| [ScheduleParallelForTransform](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForTransform.md) | Schedules an IJobParallelForTransform job. |
| [ScheduleParallelForTransformReadOnly](Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForTransformReadOnly.md) | Schedules an IJobParallelForTransform job with read-only access to the transform data. |
