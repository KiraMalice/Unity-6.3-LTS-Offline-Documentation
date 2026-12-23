---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasInteger.html"
source_sha256: fdca2ec9380edb0614d07c9053b69e1052ed7ec738cb5690bd4d138994423a2f
---

# [Material](Material.md).HasInteger

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasInteger(string name);
```

## Declaration

```csharp
public bool HasInteger(int nameID);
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

Checks if the ShaderLab file assigned to the Material has an Integer property with the given name.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
