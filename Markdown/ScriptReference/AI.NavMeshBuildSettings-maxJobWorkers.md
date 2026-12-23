---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-maxJobWorkers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-maxJobWorkers.html"
source_sha256: a2caab3dc2b6520724035697c87917dd59e475146e61524a3fb5eeb198d232a1
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).maxJobWorkers

## Declaration

```csharp
public uint maxJobWorkers;
```

### Description

The maximum number of worker threads that the build process can utilize when building a NavMesh with these settings.

A value between 1 and [JobsUtility.JobWorkerCount](Unity.Jobs.LowLevel.Unsafe.JobsUtility.JobWorkerCount.md) (inclusive) causes the build process to schedule all of the work within that number of jobs when building a NavMesh. Each job computes as many NavMesh tiles as it can grab, after it has finished computing the previous tiles.  
A value of 0 or higher than `JobsUtility.JobWorkerCount` causes the build process to use all of the available worker threads. In this case, it computes each tile in its own separate job. The build process also computes each tile in a separate job when the number of tiles that need computing is less than the number of worker threads.  
  
The default value is 0.  
  
Additional resources: [tileSize](AI.NavMeshBuildSettings-tileSize.md).
