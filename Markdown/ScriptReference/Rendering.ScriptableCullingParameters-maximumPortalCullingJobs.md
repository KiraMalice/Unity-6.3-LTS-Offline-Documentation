---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-maximumPortalCullingJobs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-maximumPortalCullingJobs.html"
source_sha256: 0d722be255cd84fae92f04b23f4f509fe68dcfba07e23f43e880ae162f8c19f5
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).maximumPortalCullingJobs

## Declaration

```csharp
public int maximumPortalCullingJobs;
```

### Description

This parameter controls how many active jobs contribute to occlusion culling.

The value must be in the range of 1 to 16. The default value is 6. The best amount of jobs depends on your scene.  
  
 When the culling system performs culling in the scene, it can divide the area on the screen into a grid. Each job handles a cell in the grid.  
  
 The higher the job count, the more cells are in the grid and the smaller they are. If you have more jobs with smaller workloads, Unity performs better by culling faster.  
  
 \*\*Note:\*\* Each job has some overhead, so adding more jobs does not always increase performance. It takes a little effort to start a [thread](../Manual/JobSystemOverview#multithreading.html) and join the results. If your performance is low, try adjusting this value to a lower number.  
  
 Additional resources: [ScriptableCullingParameters.cullingJobsLowerLimit](Rendering.ScriptableCullingParameters-cullingJobsLowerLimit.md), [ScriptableCullingParameters.cullingJobsUpperLimit](Rendering.ScriptableCullingParameters-cullingJobsUpperLimit.md).
