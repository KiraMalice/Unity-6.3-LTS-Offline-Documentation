---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasConstantBuffer.html"
source_sha256: b9b1274c99308f0c09c7ae7c010e938bf517bd33d28fd0b992b2f2d5f48d40a3
---

# [Material](Material.md).HasConstantBuffer

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasConstantBuffer(string name);
```

## Declaration

```csharp
public bool HasConstantBuffer(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| name | The name of the property. |

### Returns

**bool**
Returns true if the ShaderLab file assigned to the Material has this property.

### Description

Checks if the ShaderLab file assigned to the Material has a ConstantBuffer property with the given name.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
