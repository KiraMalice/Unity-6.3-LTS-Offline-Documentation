---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClosestPointCommand.ScheduleBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClosestPointCommand.ScheduleBatch.html"
source_sha256: 8fda8d131cd7901a07b7b8b6cca220bdbced39c5e95b3166f6e249941bfa614b
---

# [ClosestPointCommand](ClosestPointCommand.md).ScheduleBatch

## Declaration

```csharp
public static Unity.Jobs.JobHandle ScheduleBatch(NativeArray<ClosestPointCommand> commands,
NativeArray<Vector3> results,
int minCommandsPerJob,
Unity.Jobs.JobHandle dependsOn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A NativeArray of the ClosestPointCommands to perform. |
| results | A NativeArray of the Vector3 where the results of the commands are stored. |
| minCommandsPerJob | The minimum number of jobs which should be performed in a single job. |
| dependsOn | A JobHandle of a job which must be completed before the closest point starts. |

### Returns

**JobHandle**
The JobHandle of the job that performs the closest point commands.

### Description

Schedule a batch of closest points which are performed in a job.
