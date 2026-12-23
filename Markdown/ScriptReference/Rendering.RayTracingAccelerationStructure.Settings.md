---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.Settings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.Settings.html"
source_sha256: 8d7c7f496a65e767082cc39daf8feef2f1f86bd4ec48958090a1befeb4e87e5a
---

# Settings

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Defines whether Unity or the user updates a RayTracingAccelerationStructure. Also provides additional filtering and acceleration structure build options.

### Properties

| Property | Description |
| --- | --- |
| [buildFlagsDynamicGeometries](Rendering.RayTracingAccelerationStructure.Settings-buildFlagsDynamicGeometries.md) | The flags Unity uses when it builds acceleration structures associated with dynamic geometries. |
| [buildFlagsStaticGeometries](Rendering.RayTracingAccelerationStructure.Settings-buildFlagsStaticGeometries.md) | The flags Unity uses when it builds acceleration structures associated with static geometries. |
| [enableCompaction](Rendering.RayTracingAccelerationStructure.Settings-enableCompaction.md) | Set to true to enable acceleration structure compaction for static geometries. |
| [layerMask](Rendering.RayTracingAccelerationStructure.Settings-layerMask.md) | A 32-bit mask that specifies which layers a ray tracing instance must be on in order to be added to the RayTracingAccelerationStructure. |
| [managementMode](Rendering.RayTracingAccelerationStructure.Settings-managementMode.md) | An enum that determines whether Unity or the user updates a RayTracingAccelerationStructure. |
| [rayTracingModeMask](Rendering.RayTracingAccelerationStructure.Settings-rayTracingModeMask.md) | Flags that determine which RayTracingModes ray tracing instances must use to be added to a RayTracingAccelerationStructure. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RayTracingAccelerationStructure.Settings](Rendering.RayTracingAccelerationStructure.Settings-ctor.md) | Initializes and returns an instance of RayTracingAccelerationStructure.Settings from the given configuration. |
