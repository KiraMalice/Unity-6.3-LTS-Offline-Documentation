---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.RayTracingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.RayTracingMode.html"
source_sha256: fc1714c7c8da8cd7b3f693a56aabb29ebc532d283abd6ff58b76a96dfc3cae65
---

# RayTracingMode

enumeration

## Declaration

```csharp

```

### Description

Options for updating a ray tracing instance added to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

Additional resources: [SystemInfo.supportsRayTracing](SystemInfo-supportsRayTracing.md).

### Properties

| Property | Description |
| --- | --- |
| [Off](Experimental.Rendering.RayTracingMode.Off.md) | Use this mode to ensure the ray tracing instances are not added to a RayTracingAccelerationStructure, and that they cannot be ray traced. |
| [Static](Experimental.Rendering.RayTracingMode.Static.md) | Use this mode to have the ray tracing instances remain static, and never update their transformation or geometry. |
| [DynamicTransform](Experimental.Rendering.RayTracingMode.DynamicTransform.md) | Use this mode to have ray tracing instances update the transformation. This mode does not update their geometry. |
| [DynamicGeometry](Experimental.Rendering.RayTracingMode.DynamicGeometry.md) | Use this mode when the associated geometry or transformation can change. |
| [DynamicGeometryManualUpdate](Experimental.Rendering.RayTracingMode.DynamicGeometryManualUpdate.md) | Use this mode when the associated geometry or transformation can change. Call RayTracingAccelerationStructure.UpdateInstanceGeometry to mark the geometry as dirty. |
