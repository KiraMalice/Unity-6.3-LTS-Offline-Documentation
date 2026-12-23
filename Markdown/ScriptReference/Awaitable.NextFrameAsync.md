---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.NextFrameAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.NextFrameAsync.html"
source_sha256: a64b540201eaf48fd25ca47c974c36ebb3f20cff18bc9ff0299ef0970011eca9
---

# [Awaitable](Awaitable.md).NextFrameAsync

## Declaration

```csharp
public static Awaitable NextFrameAsync(CancellationToken cancellationToken);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cancellationToken | Optional cancellation token. |

### Description

Resumes execution on the next frame.

**Note:** This method can only be called from the main thread and always completes on main thread.

```csharp
async Awaitable SampleSchedulingJobsForNextFrame()
{
    // Wait until end of frame to avoid competing over resources with other Unity subsystems
    await Awaitable.EndOfFrameAsync();
    var jobHandle = ScheduleSomethingWithJobSystem();
    // Let the job execute while the next frame starts
    await Awaitable.NextFrameAsync();
    jobHandle.Complete();
    // Use results of computation
}

JobHandle ScheduleSomethingWithJobSystem()
{
    ...
}
```
