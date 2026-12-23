---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.RASSettings-layerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.RASSettings-layerMask.html"
source_sha256: b930b79915040aef55464e221ffa1103faeb15da318c90e2b93c3b3dc7f35bcb
---

**Method group is Obsolete**

# [RayTracingAccelerationStructure.RASSettings](Rendering.RayTracingAccelerationStructure.RASSettings.md).layerMask

## Declaration

```csharp
Obsolete 

public int layerMask;
```

### Description

A 32-bit mask that controls which layers a [GameObject](GameObject.md) must be on in order to be added to the RayTracingAccelerationStructure.

The mask is interpreted as binary, so a mask value of -1 lets you add renderers from all layers, a value of 1 only allows objects on layer 0, a value of 2 only allows objects on layer 1, and so on.
