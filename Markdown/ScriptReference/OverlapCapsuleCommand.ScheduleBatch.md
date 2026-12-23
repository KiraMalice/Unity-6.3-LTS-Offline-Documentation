---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OverlapCapsuleCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OverlapCapsuleCommand.ScheduleBatch.html"
source_sha256: b30f470425727ca0fdb59c1f6555e2a7e920735ca4243efe994d2f11ee561841
---

# [OverlapCapsuleCommand](OverlapCapsuleCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<OverlapCapsuleCommand> commands,
NativeArray<ColliderHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the OverlapCapsuleCommands to perform. |
| results | A NativeArray of the ColliderHits where the results of the commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| maxHits | The maximum number of Colliders the overlap can hit. |
| dependsOn | A JobHandle of a job which must be completed before the overlap capsule starts. |

### Returns

**JobHandle**
The JobHandle of the job wich will perform the overlap capsule.

### Description

Schedule a batch of overlap capsule commands to perform in a job.
