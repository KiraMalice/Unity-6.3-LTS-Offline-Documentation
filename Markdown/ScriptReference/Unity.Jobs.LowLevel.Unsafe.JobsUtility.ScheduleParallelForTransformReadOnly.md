---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForTransformReadOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForTransformReadOnly.html"
source_sha256: 2e050e84b8693b4f6d1bbf5d94d7b2a4027cc856ce8d8c91722a3353c1f35934
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ScheduleParallelForTransformReadOnly

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleParallelForTransformReadOnly(ref Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobScheduleParameters parameters,
IntPtr transfromAccesssArray,
int innerloopBatchCount);
```

### Returns

**JobHandle**
A [JobHandle](Unity.Jobs.JobHandle.md) to the new job.

### Description

Schedules an [IJobParallelForTransform](Jobs.IJobParallelForTransform.md) job with read-only access to the transform data.

This method provides better parallelization because it can read all transforms in parallel instead of just parallelizing across transforms in
different hierarchies.
