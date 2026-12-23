---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.ShaderProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.ShaderProperty.html"
source_sha256: f114595021f77d368e239f8e2182cd36c665e875b59eb0682c70689cb4ff6c94
---

# [MaterialEditor](MaterialEditor.md).ShaderProperty

## Declaration

```csharp
public void ShaderProperty(MaterialProperty prop,
string label);
```

## Declaration

```csharp
public void ShaderProperty(Rect position,
MaterialProperty prop,
string label);
```

### Description

Handes UI for one shader property.

This function will draw appropriate UI for the given shader property, depending on its type.  
  
Any custom [MaterialPropertyDrawer](MaterialPropertyDrawer.md) objects defined for this property in the shader will also be applied. If you want to draw the "default" UI without any custom drawers, use [DefaultShaderProperty](MaterialEditor.DefaultShaderProperty.md) function.  
  
Additional resources: [MaterialProperty](MaterialProperty.md), [MaterialPropertyDrawer](MaterialPropertyDrawer.md).
