---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig.html"
source_sha256: a8c4866d8940c9d99b5519cc806b4dbdf1b5e87b9c344ef2bca341beea1cf3e6
---

# RayTracingGeometryInstanceConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Parameters you can use to configure ray tracing triangle geometry instances that are part of a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

The triangle geometry is specified using [GraphicsBuffers](GraphicsBuffer.md) containing vertex and index data and additional parameters.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md), [RayTracingAccelerationStructure.AddInstancesIndirect](Rendering.RayTracingAccelerationStructure.AddInstancesIndirect.md).

### Properties

| Property | Description |
| --- | --- |
| [accelerationStructureBuildFlags](Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlags.md) | The flags Unity uses when it builds the acceleration structure for the geometry referenced by this ray tracing instance configuration. |
| [accelerationStructureBuildFlagsOverride](Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlagsOverride.md) | Whether to override the build flags specified when creating a RayTracingAccelerationStructure. |
| [enableTriangleCulling](Rendering.RayTracingGeometryInstanceConfig-enableTriangleCulling.md) | Whether front/back face culling for this ray tracing instance is enabled. |
| [frontTriangleCounterClockwise](Rendering.RayTracingGeometryInstanceConfig-frontTriangleCounterClockwise.md) | Whether to flip the way triangles face in this ray tracing instance. |
| [indexBuffer](Rendering.RayTracingGeometryInstanceConfig-indexBuffer.md) | The index buffer that Unity uses to define the ray tracing geometry instance. |
| [indexCount](Rendering.RayTracingGeometryInstanceConfig-indexCount.md) | The amount of indices from indexBuffer that defines this ray tracing geometry instance. |
| [indexStart](Rendering.RayTracingGeometryInstanceConfig-indexStart.md) | The first index from indexBuffer that defines this ray tracing geometry instance. |
| [layer](Rendering.RayTracingGeometryInstanceConfig-layer.md) | The layer used by the ray tracing instance. |
| [lightProbeProxyVolume](Rendering.RayTracingGeometryInstanceConfig-lightProbeProxyVolume.md) | The LightProbeProxyVolume the ray tracing instance uses. |
| [lightProbeUsage](Rendering.RayTracingGeometryInstanceConfig-lightProbeUsage.md) | The Light Probe interpolation type for this instance. |
| [mask](Rendering.RayTracingGeometryInstanceConfig-mask.md) | The ray tracing instance mask. |
| [material](Rendering.RayTracingGeometryInstanceConfig-material.md) | The material the ray tracing instance uses. |
| [materialProperties](Rendering.RayTracingGeometryInstanceConfig-materialProperties.md) | Additional material properties to apply onto material. |
| [motionVectorMode](Rendering.RayTracingGeometryInstanceConfig-motionVectorMode.md) | Motion vector mode. |
| [rayTracingMode](Rendering.RayTracingGeometryInstanceConfig-rayTracingMode.md) | The RayTracingMode that you can use to control how the geometry associated with a ray tracing instance is updated. |
| [renderingLayerMask](Rendering.RayTracingGeometryInstanceConfig-renderingLayerMask.md) | A mask that you can access in HLSL with unity\_RenderingLayer built-in shader uniform. |
| [subMeshFlags](Rendering.RayTracingGeometryInstanceConfig-subMeshFlags.md) | Flags that determine the ray-geometry intersection behavior relative to material type during ray tracing. |
| [vertexAttributes](Rendering.RayTracingGeometryInstanceConfig-vertexAttributes.md) | An array of vertex attributes that define the vertex format of vertexBuffer. |
| [vertexBuffer](Rendering.RayTracingGeometryInstanceConfig-vertexBuffer.md) | The vertex buffer that Unity uses to define the ray tracing geometry instance. |
| [vertexCount](Rendering.RayTracingGeometryInstanceConfig-vertexCount.md) | The amount of vertices from vertexBuffer that defines this ray tracing geometry instance. |
| [vertexStart](Rendering.RayTracingGeometryInstanceConfig-vertexStart.md) | The index of the first vertex from vertexBuffer that defines this ray tracing geometry instance. |
