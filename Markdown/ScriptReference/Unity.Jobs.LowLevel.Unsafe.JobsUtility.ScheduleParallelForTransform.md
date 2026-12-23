---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForTransform.html"
source_sha256: 5bc7046546d69a4b82f79b7fabc812e93c1143a28da8bf62c005d568ddff90dd
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ScheduleParallelForTransform

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleParallelForTransform(ref Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobScheduleParameters parameters,
IntPtr transfromAccesssArray);
```

### Returns

**JobHandle**
A [JobHandle](Unity.Jobs.JobHandle.md) to the new job.

### Description

Schedules an [IJobParallelForTransform](Jobs.IJobParallelForTransform.md) job.
