---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetTexDim.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetTexDim.html"
source_sha256: 7ff3ff847602924db0c21b7daf8363a226fbb45826fcb6dd6a2d3905cdca1c7c
---

**Method group is Obsolete**

# [ShaderUtil](ShaderUtil.md).GetTexDim

## Declaration

```csharp
Obsolete 


public static Rendering.TextureDimension GetTexDim(Shader s,
int propertyIdx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The shader to get the property from. |
| propertyIdx | The property index to use. |

### Returns

**TextureDimension**
Texture dimension.

### Description

Gets texture dimension of a shader property.

Additional resources: [TextureDimension](Rendering.TextureDimension.md), [GetPropertyCount](ShaderUtil.GetPropertyCount.md).
