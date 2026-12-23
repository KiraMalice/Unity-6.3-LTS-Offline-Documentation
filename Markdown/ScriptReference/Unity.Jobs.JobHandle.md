---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.JobHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.JobHandle.html"
source_sha256: 3d7a56d455d344b995bc78fab8b347ef7fa88ef8cd48786a966f5b7b6d400e62
---

# JobHandle

struct in
Unity.Jobs

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a handle to a job, which uniquely identifies a job scheduled in the job system.

### Properties

| Property | Description |
| --- | --- |
| [IsCompleted](Unity.Jobs.JobHandle.IsCompleted.md) | Determines if a task is running. |

### Public Methods

| Method | Description |
| --- | --- |
| [Complete](Unity.Jobs.JobHandle.Complete.md) | Ensures that a job has completed. |

### Static Methods

| Method | Description |
| --- | --- |
| [CheckFenceIsDependencyOrDidSyncFence](Unity.Jobs.JobHandle.CheckFenceIsDependencyOrDidSyncFence.md) | CheckFenceIsDependencyOrDidSyncFence. |
| [CombineDependencies](Unity.Jobs.JobHandle.CombineDependencies.md) | Combines multiple dependencies into a single dependency. |
| [CompleteAll](Unity.Jobs.JobHandle.CompleteAll.md) | Ensures that all jobs have completed. |
| [ScheduleBatchedJobs](Unity.Jobs.JobHandle.ScheduleBatchedJobs.md) | Makes Schedule methods available to worker threads. |
