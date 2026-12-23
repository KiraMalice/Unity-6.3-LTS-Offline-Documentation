---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasColor.html"
source_sha256: 347162725684ff7794ca34a0a7c0bb09a21607aab3df4418a9d01e3689f356f3
---

# [Material](Material.md).HasColor

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasColor(string name);
```

## Declaration

```csharp
public bool HasColor(int nameID);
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

Checks if the ShaderLab file assigned to the Material has a Color property with the given name.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
