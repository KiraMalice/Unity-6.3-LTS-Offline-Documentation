---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasFloat.html"
source_sha256: f9cdd4de5bb141ea974707d95c5e66c9d2f3af4647ac49ac842aba28f96b15ee
---

# [Material](Material.md).HasFloat

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasFloat(string name);
```

## Declaration

```csharp
public bool HasFloat(int nameID);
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

Checks if the ShaderLab file assigned to the Material has a Float property with the given name. This also works with the Float Array property.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md), [HasVector](Material.HasVector.md).
