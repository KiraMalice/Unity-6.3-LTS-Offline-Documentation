---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-numIterationsEnclosingSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-numIterationsEnclosingSphere.html"
source_sha256: add2f6827bb18669069fc43a28e89b62e317ff624977a1b2658d9c792cba9e35
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).numIterationsEnclosingSphere

## Declaration

```csharp
public int numIterationsEnclosingSphere;
```

### Description

When [ScriptableCullingParameters.conservativeEnclosingSphere](Rendering.ScriptableCullingParameters-conservativeEnclosingSphere.md) is `true`, the algorithm for calculating the position and size of the culling sphere is a conservative iterative solution. This property controls the number of iterations used in the method.  
  
 Default value is 64.  
  
 Increasing the number of iterations will reduce the culling sphere to be closer to the absolute minimun enclosing sphere, but will also require more CPU computation. Reducing the number of iterations will make the culling sphere larger.  
  
 Additional resources: [ScriptableCullingParameters.conservativeEnclosingSphere](Rendering.ScriptableCullingParameters-conservativeEnclosingSphere.md), [ShadowSplitData.cullingSphere](Rendering.ShadowSplitData-cullingSphere.md).
