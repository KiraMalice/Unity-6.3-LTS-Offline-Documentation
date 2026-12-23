---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.Settings-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.Settings-ctor.html"
source_sha256: a3e9dd01dd23c61cb49b6b6eaa69608571843610bf5d7b44b2ad2611bcecb580
---

# RayTracingAccelerationStructure.Settings Constructor

## Declaration

```csharp
public RayTracingAccelerationStructure.Settings();
```

## Declaration

```csharp
public RayTracingAccelerationStructure.Settings(Rendering.RayTracingAccelerationStructure.ManagementMode sceneManagementMode,
Rendering.RayTracingAccelerationStructure.RayTracingModeMask rayTracingModeMask,
int layerMask);
```

## Declaration

```csharp
public RayTracingAccelerationStructure.Settings(Rendering.RayTracingAccelerationStructure.ManagementMode sceneManagementMode,
Rendering.RayTracingAccelerationStructure.RayTracingModeMask rayTracingModeMask,
int layerMask,
Rendering.RayTracingAccelerationStructureBuildFlags buildFlagsStaticGeometries,
Rendering.RayTracingAccelerationStructureBuildFlags buildFlagsDynamicGeometries);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sceneManagementMode | Whether Unity or the user manages a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md). |
| rayTracingModeMask | The mask that determines which ray tracing instances are added to the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) based on their `RayTracingMode`. |
| layerMask | The mask that determines which ray tracing instances are added to the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) based on their layer. |
| buildFlagsStaticGeometries | The flags Unity uses when it builds acceleration structures associated with static geometries. |
| buildFlagsDynamicGeometries | The flags Unity uses when it builds acceleration structures associated with dynamic geometries. |

### Description

Initializes and returns an instance of RayTracingAccelerationStructure.Settings from the given configuration.
