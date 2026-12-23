---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshWorld.AddDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshWorld.AddDependency.html"
source_sha256: 749b29b01b850b8dc9fba111f030453b5980207af17cd7863be7dce9d343f568
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshWorld](Experimental.AI.NavMeshWorld.md).AddDependency

## Declaration

```csharp
Obsolete 


public void AddDependency(Unity.Jobs.JobHandle job);
```

### Parameters

| Parameter | Description |
| --- | --- |
| job | The job that needs to be completed before the NavMesh world can be modified in any way. |

### Description

Tells the NavMesh world to halt any changes until the specified job is completed.

When jobs process Experimental.AI.NavMeshQuery operations, it is essential that the NavMesh data does not change. Thus, every time a job of that type is scheduled its [JobHandle](Unity.Jobs.JobHandle.md) must be passed to the NavMeshWorld using this method. Otherwise, an exception will be thrown when the project is running in the Editor.  
  
Additional resources: [IJob](Unity.Jobs.IJob.md), [IJobParallelFor](Unity.Jobs.IJobParallelFor.md).
