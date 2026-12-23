---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetTextureScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetTextureScale.html"
source_sha256: bdd36ce126896b4cab798caf6928408bae8404aeb16f54e2e64b5b9fc8eebf2d
---

**Method group is Obsolete**

# [MaterialEditor](MaterialEditor.md).GetTextureScale

## Declaration

```csharp
Obsolete 


public Vector2 GetTextureScale(string propertyName,
out bool hasMixedValueX,
out bool hasMixedValueY);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | Name of the texture property that you wish to examine the scale of. |
| hasMixedValueX | Does the x scale have multiple values? |
| hasMixedValueY | Does the y scale have multiple values? |

### Description

Get the value of a given texture scale for a given texture property.
