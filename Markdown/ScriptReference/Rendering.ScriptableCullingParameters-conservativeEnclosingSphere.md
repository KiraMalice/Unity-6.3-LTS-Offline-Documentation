---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-conservativeEnclosingSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-conservativeEnclosingSphere.html"
source_sha256: 6bb3cde4560da524737c9d94e6881b353963f3c7ace3c7e19522e76ed93821b7
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).conservativeEnclosingSphere

## Declaration

```csharp
public bool conservativeEnclosingSphere;
```

### Description

This property enables a conservative method for calculating the size and position of the minimal enclosing sphere around the frustum cascade corner points for shadow culling.

The default value is `false` (disabled) to give control over enabling this method to the render pipeline for compatibility.  
  
 The high level shadow mapping algorithms require a culling sphere for each frustum cascade slice which contains the entire individual cascade volume.  
  
 When this property is set to `false`, the shadow culling implementation uses spheres that are smaller than the cascade volume and also misaligned, which causes shadow casters to be culled in the corners of the cascades erroneously.  
  
 When this property is set to `true`, the shadow culling implementation uses spheres which contain the entire cascade within the culling sphere. The methods uses a conservative and iterative solution, and the number of iterations can be set using [ScriptableCullingParameters.numIterationsEnclosingSphere](Rendering.ScriptableCullingParameters-numIterationsEnclosingSphere.md).  
  
 Setting this property to `true` may slightly increase the culling sphere size, which will cause the shadow map to cover a larger world space and increase perspective aliasing.  
  
 Additional resources: [ShadowSplitData.cullingSphere](Rendering.ShadowSplitData-cullingSphere.md).
