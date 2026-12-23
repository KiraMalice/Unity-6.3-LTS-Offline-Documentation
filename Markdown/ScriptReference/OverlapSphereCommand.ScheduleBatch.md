---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/OverlapSphereCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/OverlapSphereCommand.ScheduleBatch.html"
source_sha256: 26e81afe887eb2a366dcb89fb6739fc177661b90796ec8330f799aebf7e9984b
---

# [OverlapSphereCommand](OverlapSphereCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<OverlapSphereCommand> commands,
NativeArray<ColliderHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the OverlapSphereCommands to perform. |
| results | A NativeArray of the ColliderHits where the results of the commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| maxHits | The maximum number of Colliders the overlap can hit. |
| dependsOn | A JobHandle of a job which must be completed before the overlap sphere starts. |

### Returns

**JobHandle**
The JobHandle of the job which will perform the overlap sphere.

### Description

Schedule a batch of overlap sphere commands to perform in a job.
