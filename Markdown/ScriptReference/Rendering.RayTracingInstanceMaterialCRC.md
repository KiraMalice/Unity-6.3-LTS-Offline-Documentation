---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceMaterialCRC.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceMaterialCRC.html"
source_sha256: c67b0608c0490958e72cd5cdf1de7a3a7dd34b80df4d7d74a7d2181f39988bfa
---

# RayTracingInstanceMaterialCRC

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A Material instance id and CRC hash value pair. This information is returned by a [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) call.

Additional resources: [RayTracingInstanceCullingFlags](Rendering.RayTracingInstanceCullingFlags.md), [Material.ComputeCRC](Material.ComputeCRC.md), [RayTracingInstanceCullingResults](Rendering.RayTracingInstanceCullingResults.md).

### Properties

| Property | Description |
| --- | --- |
| [crc](Rendering.RayTracingInstanceMaterialCRC-crc.md) | The CRC hash value of a Material that was computed during a RayTracingAccelerationStructure.CullInstances call. |
| [instanceID](Rendering.RayTracingInstanceMaterialCRC-instanceID.md) | The Material instance id whose Material CRC was computed during the RayTracingAccelerationStructure.CullInstances call. |
