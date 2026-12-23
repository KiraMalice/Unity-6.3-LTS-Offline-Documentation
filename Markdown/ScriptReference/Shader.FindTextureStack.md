---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.FindTextureStack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.FindTextureStack.html"
source_sha256: 0fef15cf459d4a349aee0f982f02286c928655e8ed54db75498d05822fa89205
---

# [Shader](Shader.md).FindTextureStack

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public bool FindTextureStack(int propertyIndex,
out string stackName,
out int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyIndex | Index of the property. |
| stackName | On exit, contanis the name of the stack if one was found. |
| layerIndex | On exit, contains the stack layer index of the texture property. |

### Returns

**bool**
True, if a stack was found for the given texture property, false if not.

### Description

Find the name of a texture stack a texture belongs too.
