---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForDeferArraySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.ScheduleParallelForDeferArraySize.html"
source_sha256: 8a625383ad4bb73d4fb2cc3ba8ea08f2b6a5be31c571385fd958a7b7a7e20ced
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).ScheduleParallelForDeferArraySize

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleParallelForDeferArraySize(ref Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobScheduleParameters parameters,
int innerloopBatchCount,
void* listData,
void* listDataAtomicSafetyHandle);
```

### Returns

**JobHandle**
A [JobHandle](Unity.Jobs.JobHandle.md) to the new job.

### Description

Schedules a [IJobParallelFor](Unity.Jobs.IJobParallelFor.md) job.
