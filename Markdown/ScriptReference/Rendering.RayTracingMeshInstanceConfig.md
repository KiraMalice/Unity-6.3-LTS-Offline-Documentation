---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig.html"
source_sha256: ef1ca26efd3fe64ae1acde92a137b3c5acc2c207abc5b07eb81d10ad157fc326
---

# RayTracingMeshInstanceConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Parameters you can use to configure ray tracing [Mesh](Mesh.md) instances that are part of a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

This structure groups common parameters between different ray tracing instances.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.AddInstances](Rendering.RayTracingAccelerationStructure.AddInstances.md).

### Properties

| Property | Description |
| --- | --- |
| [accelerationStructureBuildFlags](Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlags.md) | The flags Unity uses when it builds the acceleration structure for the geometry referenced by this ray tracing instance configuration. |
| [accelerationStructureBuildFlagsOverride](Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlagsOverride.md) | Whether to override the build flags specified when creating a RayTracingAccelerationStructure. |
| [enableTriangleCulling](Rendering.RayTracingMeshInstanceConfig-enableTriangleCulling.md) | Whether front/back face culling for this ray tracing instance is enabled. |
| [frontTriangleCounterClockwise](Rendering.RayTracingMeshInstanceConfig-frontTriangleCounterClockwise.md) | Whether to flip the way triangles face in this ray tracing instance. |
| [layer](Rendering.RayTracingMeshInstanceConfig-layer.md) | The Layer used by the ray tracing instance. |
| [lightProbeProxyVolume](Rendering.RayTracingMeshInstanceConfig-lightProbeProxyVolume.md) | The LightProbeProxyVolume the ray tracing instance uses. |
| [lightProbeUsage](Rendering.RayTracingMeshInstanceConfig-lightProbeUsage.md) | The Light probe interpolation type for this instance. |
| [mask](Rendering.RayTracingMeshInstanceConfig-mask.md) | The ray tracing instance mask. |
| [material](Rendering.RayTracingMeshInstanceConfig-material.md) | The material the ray tracing instance uses. |
| [materialProperties](Rendering.RayTracingMeshInstanceConfig-materialProperties.md) | Additional material properties to apply onto material. |
| [mesh](Rendering.RayTracingMeshInstanceConfig-mesh.md) | The mesh to add to a RayTracingAccelerationStructure. |
| [meshLod](Rendering.RayTracingMeshInstanceConfig-meshLod.md) | The Mesh LOD to select for this instance. Does nothing if the mesh does not have Mesh LODs. A value of -1 will include the entire index range. |
| [motionVectorMode](Rendering.RayTracingMeshInstanceConfig-motionVectorMode.md) | Motion vector mode. |
| [rayTracingMode](Rendering.RayTracingMeshInstanceConfig-rayTracingMode.md) | The RayTracingMode that you can use to control how the geometry associated with a mesh ray tracing instance is updated. |
| [renderingLayerMask](Rendering.RayTracingMeshInstanceConfig-renderingLayerMask.md) | A mask that you can access in HLSL with unity\_RenderingLayer built-in shader uniform. |
| [subMeshFlags](Rendering.RayTracingMeshInstanceConfig-subMeshFlags.md) | Flags that determine how rays intersect the geometry for each sub-mesh relative to material type during ray tracing. |
| [subMeshIndex](Rendering.RayTracingMeshInstanceConfig-subMeshIndex.md) | The index of a sub-mesh when the mesh contains multiple sub-meshes. |
