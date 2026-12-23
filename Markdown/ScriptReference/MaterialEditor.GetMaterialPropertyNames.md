---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetMaterialPropertyNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetMaterialPropertyNames.html"
source_sha256: b94ec1b4bc4583f7f0c86edbd1f00b0db480145eb47398968542cdcc1a0085e9
---

# [MaterialEditor](MaterialEditor.md).GetMaterialPropertyNames

## Declaration

```csharp
public static string[] GetMaterialPropertyNames(Object[] mats);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mats | The selected materials. |

### Returns

**string[]**
Returns the material property names.

### Description

Gets the shader property names of the materials you pass in.

When implementing custom MaterialEditors, you'd usually pass the `this.targets` array to this function, where `this.targets` is all the selected materials.  
  
Additional resources: [MaterialProperty](MaterialProperty.md).
