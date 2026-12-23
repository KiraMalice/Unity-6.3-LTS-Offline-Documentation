---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastCommand.ScheduleBatch.html"
source_sha256: 3eea1fbf450c631857e9949b67c2663db532d9eae22fb885655888f1fa3f798b
---

# [RaycastCommand](RaycastCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<RaycastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the RaycastCommands to perform. |
| results | A NativeArray of the RaycastHits where the results of the commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| dependsOn | A JobHandle of a job which must be completed before the raycast starts. |
| maxHits | The maximum number of Colliders the ray can hit. |

### Returns

**JobHandle**
The JobHandle of the job which will perform the raycasts.

### Description

Schedule a batch of raycasts to perform in a job.

---

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<RaycastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the RaycastCommands to perform. |
| results | A NativeArray of the RaycastHits where the results of the commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| dependsOn | A JobHandle of a job which must be completed before the raycast starts. |

### Returns

**JobHandle**
The JobHandle of the job which will perform the raycasts.

### Description

Schedule a batch of raycasts to perform in a job.

By default maxHits in this variant is set to 1.
