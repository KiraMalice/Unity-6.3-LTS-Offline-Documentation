---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetMaterialProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetMaterialProperty.html"
source_sha256: 6b59e315cecd40d6456291e09e427e94c35455608ef25d71d77e02d14dd4828c
---

# [MaterialEditor](MaterialEditor.md).GetMaterialProperty

## Declaration

```csharp
public static MaterialProperty GetMaterialProperty(Object[] mats,
string name);
```

## Declaration

```csharp
public static MaterialProperty GetMaterialProperty(Object[] mats,
int propertyIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mats | The selected materials. |
| name | Property name. |
| propertyIndex | Property index. |

### Returns

**MaterialProperty**
Returns the property at the specified index.

### Description

Get information about a single shader property.

When implementing custom MaterialEditors, you'd usually pass the `this.targets` array to this function, where `this.targets` is all the selected materials.  
  
Additional resources: [GetMaterialProperties](MaterialEditor.GetMaterialProperties.md), [MaterialProperty](MaterialProperty.md).
