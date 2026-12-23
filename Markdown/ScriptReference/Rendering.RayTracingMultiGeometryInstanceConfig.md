---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig.html"
source_sha256: e5c05b5d871f85edc5e1cc4bdfba809ee6addb1b40592977b41ec688500e268c
---

# RayTracingMultiGeometryInstanceConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Parameters you can use to configure ray tracing instances that are part of a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

The geometries used by the ray tracing instances are specified using shared [GraphicsBuffers](GraphicsBuffer.md) containing vertex and index data and additional parameters.  
  
Refer to the [RayTracingAccelerationStructure.AddInstancesIndirect](Rendering.RayTracingAccelerationStructure.AddInstancesIndirect.md) method for additional information regarding how to specify ray tracing instances that reference geometries and materials from this configuration structure.  
  
Additional resources: [RayTracingAccelerationStructure.AddInstancesIndirect](Rendering.RayTracingAccelerationStructure.AddInstancesIndirect.md), [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).

### Properties

| Property | Description |
| --- | --- |
| [accelerationStructureBuildFlags](Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlags.md) | The flags Unity uses when it builds the acceleration structures for the geometries referenced by this ray tracing instance configuration. |
| [accelerationStructureBuildFlagsOverride](Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlagsOverride.md) | Whether to override the build flags specified when creating a RayTracingAccelerationStructure. |
| [enableTriangleCulling](Rendering.RayTracingMultiGeometryInstanceConfig-enableTriangleCulling.md) | Whether front/back face culling for the ray tracing instances is enabled. |
| [frontTriangleCounterClockwise](Rendering.RayTracingMultiGeometryInstanceConfig-frontTriangleCounterClockwise.md) | Whether to flip the way triangles face in the geometries reference by ray tracing instances. |
| [indexBuffer](Rendering.RayTracingMultiGeometryInstanceConfig-indexBuffer.md) | The index buffer that Unity uses to define geometries used by ray tracing instances. |
| [layer](Rendering.RayTracingMultiGeometryInstanceConfig-layer.md) | The layer used by the ray tracing instances. |
| [mask](Rendering.RayTracingMultiGeometryInstanceConfig-mask.md) | The mask used by ray tracing instances. |
| [materialProperties](Rendering.RayTracingMultiGeometryInstanceConfig-materialProperties.md) | Additional material properties to apply onto materials. |
| [materials](Rendering.RayTracingMultiGeometryInstanceConfig-materials.md) | The materials the ray tracing instances use. |
| [motionVectorMode](Rendering.RayTracingMultiGeometryInstanceConfig-motionVectorMode.md) | Motion vector mode. |
| [rayTracingMode](Rendering.RayTracingMultiGeometryInstanceConfig-rayTracingMode.md) | The RayTracingMode that you can use to control how the geometries used by ray tracing instances are updated. |
| [renderingLayerMask](Rendering.RayTracingMultiGeometryInstanceConfig-renderingLayerMask.md) | A mask that you can access in HLSL with unity\_RenderingLayer built-in shader uniform. |
| [subGeometries](Rendering.RayTracingMultiGeometryInstanceConfig-subGeometries.md) | The geometry configurations the ray tracing instances use. |
| [subGeometriesValidation](Rendering.RayTracingMultiGeometryInstanceConfig-subGeometriesValidation.md) | Whether to validate the entries in the subGeometries array relative to vertexBuffer and indexBuffer buffers. |
| [vertexAttributes](Rendering.RayTracingMultiGeometryInstanceConfig-vertexAttributes.md) | An array of vertex attributes that define the vertex format of vertexBuffer. |
| [vertexBuffer](Rendering.RayTracingMultiGeometryInstanceConfig-vertexBuffer.md) | The vertex buffer that Unity uses to define geometries used by ray tracing instances. |
