---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoxcastCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoxcastCommand.ScheduleBatch.html"
source_sha256: 253d9c285a0d6fefaf2f310f802fe0752a1088d9e6ce68d7e6db1e478e168e06
---

# [BoxcastCommand](BoxcastCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<BoxcastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
int maxHits,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the BoxcastCommand to perform. |
| results | A NativeArray of RaycastHit where the result of commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| maxHits | The maximum number of Colliders the BoxCast can hit. |
| dependsOn | A JobHandle of a job that must be completed before performing the box casts. |

### Returns

**JobHandle**
Returns a JobHandle of the job that will perform the box casts.

### Description

Schedules a batch of boxcasts to be performed in a job.

---

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<BoxcastCommand> commands,
NativeArray<RaycastHit> results,
int minCommandsPerJob,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the BoxcastCommand to perform. |
| results | A NativeArray of RaycastHit where the result of commands are stored. |
| minCommandsPerJob | The minimum number of commands to perform in a single job. |
| dependsOn | A JobHandle of a job that must be completed before performing the box casts. |

### Returns

**JobHandle**
Returns a JobHandle of the job that will perform the box casts.

### Description

Schedules a batch of boxcasts to be performed in a job.

By default maxHits in this variant is set to 1.
