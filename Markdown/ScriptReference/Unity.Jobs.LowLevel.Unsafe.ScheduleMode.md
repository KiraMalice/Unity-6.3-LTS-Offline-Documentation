---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.ScheduleMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.ScheduleMode.html"
source_sha256: 9461354f57846b868dfa8a1218a3b1640e19b627215c5ba6f3ca94e4a1e88282
---

# ScheduleMode

enumeration

## Declaration

```csharp

```

### Description

Options for scheduling a managed job.

### Properties

| Property | Description |
| --- | --- |
| [Run](Unity.Jobs.LowLevel.Unsafe.ScheduleMode.Run.md) | Run a job immediately on calling thread. |
| [Parallel](Unity.Jobs.LowLevel.Unsafe.ScheduleMode.Parallel.md) | Schedule a job to run on multiple worker threads if possible. Jobs that can't run concurrently run on one thread only. |
| [Single](Unity.Jobs.LowLevel.Unsafe.ScheduleMode.Single.md) | Schedule a job to run on a single worker thread. |
