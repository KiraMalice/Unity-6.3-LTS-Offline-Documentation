---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.EnforceJobResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.EnforceJobResult.html"
source_sha256: 0cc8c411eb94a57a5769055124d3539d9047b50d57dc82e7836fe09c2bacf4f5
---

# EnforceJobResult

enumeration

## Declaration

```csharp

```

### Description

Enumerates the possible values returned by [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) methods that wait for all jobs accessing the native container associated with the handle to finish.

The members of this enum describe whether the job system had to wait for any jobs to finish.  
  
The following methods use this enum as a return type:

- [AtomicSafetyHandle.EnforceAllBufferJobsHaveCompleted](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.EnforceAllBufferJobsHaveCompleted.md)
- [AtomicSafetyHandle.EnforceAllBufferJobsHaveCompletedAndDisableReadWrite](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.EnforceAllBufferJobsHaveCompletedAndDisableReadWrite.md)
- [AtomicSafetyHandle.EnforceAllBufferJobsHaveCompletedAndRelease](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.EnforceAllBufferJobsHaveCompletedAndRelease.md).

### Properties

| Property | Description |
| --- | --- |
| [AllJobsAlreadySynced](Unity.Collections.LowLevel.Unsafe.EnforceJobResult.AllJobsAlreadySynced.md) | Indicates that all jobs were already complete at the time of the wait request. |
| [DidSyncRunningJobs](Unity.Collections.LowLevel.Unsafe.EnforceJobResult.DidSyncRunningJobs.md) | Indicates that the job system waited for at least one job to finish. |
| [HandleWasAlreadyDeallocated](Unity.Collections.LowLevel.Unsafe.EnforceJobResult.HandleWasAlreadyDeallocated.md) | Indicates that the job system didn't wait because the AtomicSafetyHandle was invalid, likely because the associated container had already been deallocated. |
