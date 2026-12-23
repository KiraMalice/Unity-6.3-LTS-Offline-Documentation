---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig.html"
source_sha256: b4dd9d9cb352e95be0b4510eb1633ba2422b7391fc9e3c0e1163ab9250c82008
---

# RayTracingAABBsInstanceConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The parameters you use to add an instance of ray tracing axis-aligned bounding boxes (AABBs) to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

Use this structure to share parameters across different ray tracing AABBs instances.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.RemoveInstance](Rendering.RayTracingAccelerationStructure.RemoveInstance.md).

### Properties

| Property | Description |
| --- | --- |
| [aabbBuffer](Rendering.RayTracingAABBsInstanceConfig-aabbBuffer.md) | The GraphicsBuffer that defines a list of axis-aligned bounding boxes (AABBs). |
| [aabbCount](Rendering.RayTracingAABBsInstanceConfig-aabbCount.md) | The number of AABBs Unity uses when you build the acceleration structure for this ray tracing instance. |
| [aabbOffset](Rendering.RayTracingAABBsInstanceConfig-aabbOffset.md) | The index of the first AABB Unity uses from RayTracingAABBsInstanceConfig.aabbBuffer. |
| [accelerationStructureBuildFlags](Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlags.md) | The flags Unity uses when it builds the acceleration structure for the geometry referenced by this ray tracing instance configuration. |
| [accelerationStructureBuildFlagsOverride](Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlagsOverride.md) | Whether to override the build flags specified when creating a RayTracingAccelerationStructure. |
| [dynamicGeometry](Rendering.RayTracingAABBsInstanceConfig-dynamicGeometry.md) | Whether the data in RayTracingAABBsInstanceConfig.aabbBuffer is dynamic. |
| [layer](Rendering.RayTracingAABBsInstanceConfig-layer.md) | The Layer used by the ray tracing instance. |
| [mask](Rendering.RayTracingAABBsInstanceConfig-mask.md) | The ray tracing instance mask. |
| [material](Rendering.RayTracingAABBsInstanceConfig-material.md) | The Material the ray tracing instance uses. |
| [materialProperties](Rendering.RayTracingAABBsInstanceConfig-materialProperties.md) | Additional MaterialPropertyBlock properties to apply to the Material. |
| [opaqueMaterial](Rendering.RayTracingAABBsInstanceConfig-opaqueMaterial.md) | Determines whether Unity considers the material opaque. |
