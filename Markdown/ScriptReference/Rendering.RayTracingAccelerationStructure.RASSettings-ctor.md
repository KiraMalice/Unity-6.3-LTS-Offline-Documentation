---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.RASSettings-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.RASSettings-ctor.html"
source_sha256: 7d5b18c9b19c2053c2712f043fb1253c76987253aefbffd7a5d57d2773f7a278
---

**Method group is Obsolete**

# RayTracingAccelerationStructure.RASSettings Constructor

## Declaration

```csharp
Obsolete 


public RayTracingAccelerationStructure.RASSettings(Rendering.RayTracingAccelerationStructure.ManagementMode sceneManagementMode,
Rendering.RayTracingAccelerationStructure.RayTracingModeMask rayTracingModeMask,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneManagementMode | Chooses whether a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) will be managed by the user or Unity Engine. |
| rayTracingModeMask | Filters Renderers to add to the RayTracingAccelerationStructure based on their RayTracingAccelerationStructure.RayTracingMode. |

### Description

Creates a RayTracingAccelerationStructure.RASSettings from the given configuration.
