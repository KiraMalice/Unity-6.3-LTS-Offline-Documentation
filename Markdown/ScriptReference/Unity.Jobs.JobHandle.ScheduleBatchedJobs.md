---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.JobHandle.ScheduleBatchedJobs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.JobHandle.ScheduleBatchedJobs.html"
source_sha256: 7db972bc2cdaa8bf658fa6ae416bd39df9301c43e78dfcdc16cf561bbc4f692b
---

# [JobHandle](Unity.Jobs.JobHandle.md).ScheduleBatchedJobs

## Declaration

```csharp
public static void ScheduleBatchedJobs();
```

### Description

Makes Schedule methods available to worker threads.

By default, jobs are only put on a local queue when using job Schedule methods. `ScheduleBatchedJobs` makes them available to the worker threads to
execute. The job system intentionally delays job execution until you call `ScheduleBatchedJobs` manually because the cost of waking up worker threads can be expensive. It's
best practic to delay waking up worker threads until a few jobs have been scheduled. If you're scheduling jobs in a loop, wait to schedule the jobs until the end of the loop.
If you do significant amounts of work on the main thread between scheduling jobs, then it can make sense to `ScheduleBatchedJobs` between each job.
