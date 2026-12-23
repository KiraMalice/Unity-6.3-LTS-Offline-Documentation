---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelFor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelFor.html"
source_sha256: 40e4bbd28e3afee689aa251cecc79893c0e7f5044940b00b11c4c322830b5258
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ScheduleParallelFor

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleParallelFor(ref Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobScheduleParameters parameters,
int arrayLength,
int innerloopBatchCount);
```

### Returns

**JobHandle**
A [JobHandle](Unity.Jobs.JobHandle.md) to the new job.

### Description

Schedules a [IJobParallelFor](Unity.Jobs.IJobParallelFor.md) job.
