---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasTexture.html"
source_sha256: 8f3c2c0b55408393cecebfed92cd99fc958b771c81c075069393a59266ad6068
---

# [Material](Material.md).HasTexture

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasTexture(string name);
```

## Declaration

```csharp
public bool HasTexture(int nameID);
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

Checks if the ShaderLab file assigned to the Material has a Texture property with the given name.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
