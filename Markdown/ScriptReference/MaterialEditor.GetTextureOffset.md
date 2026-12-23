---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetTextureOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetTextureOffset.html"
source_sha256: 804f773ea9e42cb6136029d72308b7c264c7b517de417d5a41092d09caa3d78f
---

**Method group is Obsolete**

# [MaterialEditor](MaterialEditor.md).GetTextureOffset

## Declaration

```csharp
Obsolete 


public Vector2 GetTextureOffset(string propertyName,
out bool hasMixedValueX,
out bool hasMixedValueY);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | Name of the texture property that you wish to examine the offset of. |
| hasMixedValueX | Does the x offset have multiple values? |
| hasMixedValueY | Does the y offset have multiple values? |

### Description

Get the value of a given texture offset for a given texture property.
