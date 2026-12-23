---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.RayTracingModeMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.RayTracingModeMask.html"
source_sha256: a58380b4f5f733ae5ebaa3909af5474010a903f9f3de475fac56a1fdaa15d379
---

# RayTracingModeMask

enumeration

## Declaration

```csharp

```

### Description

Flags that determine which RayTracingAccelerationStructure.RayTracingModes ray tracing instances must have in order to be added to the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

Additional resources: [Settings](Rendering.RayTracingAccelerationStructure.Settings.md).

### Properties

| Property | Description |
| --- | --- |
| [Nothing](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.Nothing.md) | Disable adding ray tracing instances to a RayTracingAccelerationStructure. |
| [Static](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.Static.md) | Add only ray tracing instances set to RayTracingMode.Static to the RayTracingAccelerationStructure. |
| [DynamicTransform](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.DynamicTransform.md) | Add only ray tracing instances that use RayTracingMode.DynamicTransform to a RayTracingAccelerationStructure. |
| [DynamicGeometry](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.DynamicGeometry.md) | Add only ray tracing instances that use RayTracingMode.DynamicGeometry to a RayTracingAccelerationStructure. |
| [DynamicGeometryManualUpdate](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.DynamicGeometryManualUpdate.md) | Add only ray tracing instances that use RayTracingMode.DynamicGeometryManualUpdate to a RayTracingAccelerationStructure. |
| [Everything](Rendering.RayTracingAccelerationStructure.RayTracingModeMask.Everything.md) | Add all ray tracing instances to a RayTracingAccelerationStructure except for those that use RayTracingMode.Off. |
