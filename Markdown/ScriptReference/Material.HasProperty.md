---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasProperty.html"
source_sha256: 167a9d21ebe74b2c68b2c9a81162b7a33d9ca42aad2dd5350e5b44c8cca438e8
---

# [Material](Material.md).HasProperty

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasProperty(string name);
```

## Declaration

```csharp
public bool HasProperty(int nameID);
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

Checks if the ShaderLab file assigned to the Material has a property with the given name.

Additional resources: [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
