---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CapsulecastCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CapsulecastCommand.ScheduleBatch.html"
source_sha256: 22b98f4f9c190063d7c0940b39c9c8189ced655432858ea09840f58c1fa18b5c
---

# [CapsulecastCommand](CapsulecastCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<CapsulecastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NaviveArray of CapsulecastCommands to perform. |
| results | A NavtiveArray of RaycastHit where the result of commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| dependsOn | A jobHandle of a job that must be completed before performing capsule casts. |
| maxHits | The maximum number of Colliders the CapsuleCast can hit. |

### Returns

**JobHandle**
Returns a JobHandle of the job that will performs the capsule casts.

### Description

Schedules a batch of capsule casts to perform in a job.

---

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<CapsulecastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NaviveArray of CapsulecastCommands to perform. |
| results | A NavtiveArray of RaycastHit where the result of commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| dependsOn | A jobHandle of a job that must be completed before performing capsule casts. |

### Returns

**JobHandle**
Returns a JobHandle of the job that will performs the capsule casts.

### Description

Schedules a batch of capsule casts to perform in a job.

By default maxHits in this variant is set to 1.
