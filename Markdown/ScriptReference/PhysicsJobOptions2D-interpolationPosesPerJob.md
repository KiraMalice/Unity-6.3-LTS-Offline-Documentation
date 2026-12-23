---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-interpolationPosesPerJob.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-interpolationPosesPerJob.html"
source_sha256: 789ebf6a8e6e2b1a1dfcc18989529d21ebd40445f352a89a45ade7f46f482543
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).interpolationPosesPerJob

## Declaration

```csharp
public int interpolationPosesPerJob;
```

### Description

Controls the minimum number of [Rigidbody2D](Rigidbody2D.md) being interpolated in each simulation job.

For an overview of these properties and advice on how to use them, see [PhysicsJobOptions2D](PhysicsJobOptions2D.md).  
  
The following job profiler names are affected by this property:  
  
• Physics2D.StoreInterpolationPosesJob  
• Physics2D.InterpolationPosesJob.
