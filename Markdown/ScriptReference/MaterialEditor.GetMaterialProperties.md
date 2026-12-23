---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetMaterialProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetMaterialProperties.html"
source_sha256: c9ee5fe24a0f04df53dd4e4841eb324619854db020a8fd0f301edc76dd0d5801
---

# [MaterialEditor](MaterialEditor.md).GetMaterialProperties

## Declaration

```csharp
public static MaterialProperty[] GetMaterialProperties(Object[] mats);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mats | The selected materials. |

### Returns

**MaterialProperty[]**
Returns the material properties.

### Description

Get shader property information of the materials you pass in.

When implementing custom MaterialEditors, you'd usually pass the `this.targets` array to this function, where `this.targets` is all the selected materials.  
  
Additional resources: [MaterialProperty](MaterialProperty.md).
