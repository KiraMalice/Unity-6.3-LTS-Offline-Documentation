---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.Schedule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobsUtility.Schedule.html"
source_sha256: 88638ca753001480bd6ca35269985169d9e3bd41db43460d1fff5e7844e38811
---

# [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md).Schedule

## Declaration

```csharp
public static Unity.Jobs.JobHandle Schedule(ref Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobScheduleParameters parameters);
```

### Returns

**JobHandle**
A [JobHandle](Unity.Jobs.JobHandle.md) to the new job.

### Description

Schedules a single [IJob](Unity.Jobs.IJob.md).
