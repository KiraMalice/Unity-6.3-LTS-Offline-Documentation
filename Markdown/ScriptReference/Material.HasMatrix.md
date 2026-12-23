---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.HasMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.HasMatrix.html"
source_sha256: 1745443975b86d904f3e58758625d447809af96f73a8ee5acba2ffb97d681253
---

# [Material](Material.md).HasMatrix

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool HasMatrix(string name);
```

## Declaration

```csharp
public bool HasMatrix(int nameID);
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

Checks if the ShaderLab file assigned to the Material has a Matrix property with the given name. This also works with the Matrix Array property.

Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [HasProperty](Material.HasProperty.md), [HasFloat](Material.HasFloat.md), [HasTexture](Material.HasTexture.md), [HasBuffer](Material.HasBuffer.md), [HasColor](Material.HasColor.md), [HasConstantBuffer](Material.HasConstantBuffer.md), [HasInt](Material.HasInt.md), [HasVector](Material.HasVector.md).
