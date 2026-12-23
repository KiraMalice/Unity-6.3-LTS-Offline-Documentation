---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OverlapBoxCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OverlapBoxCommand.ScheduleBatch.html"
source_sha256: 33cd78b68809487a716ccaddda3e0e8d2e019113d723bf6cd89161d579a219e1
---

# [OverlapBoxCommand](OverlapBoxCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<OverlapBoxCommand> commands,
NativeArray<ColliderHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the OverlapBoxCommands to perform. |
| results | A NativeArray of the ColliderHits where the results of the commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| maxHits | The maximum number of Colliders the overlap can hit. |
| dependsOn | A JobHandle of a job which must be completed before the overlap box starts. |

### Returns

**JobHandle**
The JobHandle of the job which will perform the overlap box.

### Description

Schedule a batch of overlap box commands to perform in a job.
