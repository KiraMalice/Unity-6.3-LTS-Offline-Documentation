---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasInt.html"
source_sha256: d0d02646a9e984ad6b2f3460f7ed551995ba87a78ecd2bd5709db1dbff8797f9
---

# [Material](Material.md).HasInt

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasInt(string name);
```

## Declaration

```csharp
public bool HasInt(int nameID);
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

This method is deprecated. Use [HasFloat](Material.HasFloat.md) or [HasInteger](Material.HasInteger.md) instead.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
