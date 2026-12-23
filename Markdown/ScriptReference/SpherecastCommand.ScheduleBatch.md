---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpherecastCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpherecastCommand.ScheduleBatch.html"
source_sha256: 1cc9c6da44ed7554953f1c750b15e3b7b65562a4ec57e1efb4c01e889e6b5c65
---

# [SpherecastCommand](SpherecastCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<SpherecastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of SpherecastCommands to perform. |
| results | A NattiveArray of RaycastHit where the result of commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a job. |
| dependsOn | A JobHandle of the job that must be completed before performing the sphere casts. |
| maxHits | The maximum number of Colliders the SphereCast can hit. |

### Returns

**JobHandle**
Returns a JobHandle of the job that will perform the sphere casts.

### Description

Schedules a batch of sphere casts to perform in a job.

---

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<SpherecastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NaviveArray of SpherecastCommands to perform. |
| results | A NavtiveArray of RaycastHit where the result of commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a job. |
| dependsOn | A JobHandle of the job that must be completed before performing the sphere casts. |

### Returns

**JobHandle**
Returns a JobHandle of the job that will perform the sphere casts.

### Description

Schedules a batch of sphere casts to perform in a job.

By default maxHits in this variant is set to 1.
