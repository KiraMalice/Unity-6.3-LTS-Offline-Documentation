---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetAccelerationStructure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetAccelerationStructure.html"
source_sha256: d5761c5744c27a84439dd27594dce37c1ad423e03f0873f936a0006281a14f45
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetAccelerationStructure

## Declaration

```csharp
public void SetAccelerationStructure(int nameID,
Rendering.RayTracingAccelerationStructure accelerationStructure);
```

## Declaration

```csharp
public void SetAccelerationStructure(string name,
Rendering.RayTracingAccelerationStructure accelerationStructure);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) being set. |
| nameID | The ID of the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) as given by Shader.PropertyToID. |
| accelerationStructure | The value to set the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) to. |

### Description

Sets the value for [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) property of this [RayTracingShader](Rendering.RayTracingShader.md).

The RayTracingAccelerationStructure you specify as an argument is globally visible in all ray tracing shader types (e.g. closest hit, any hit, miss, etc.).
