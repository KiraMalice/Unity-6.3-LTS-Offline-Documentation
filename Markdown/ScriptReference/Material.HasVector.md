---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasVector.html"
source_sha256: c14a24e2f0ae6472443b8d3d3731e27791bb11f0138f5d776d79aac1c9306009
---

# [Material](Material.md).HasVector

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasVector(string name);
```

## Declaration

```csharp
public bool HasVector(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |

### Returns

**bool**
Returns true if the ShaderLab file assigned to the Material has this property.

### Description

Checks if the ShaderLab file assigned to the Material has a Vector property with the given name. This also works with the Vector Array property.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasMatrix](Material.HasMatrix.md).
