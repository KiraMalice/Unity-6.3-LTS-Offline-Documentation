---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.DefaultShaderProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.DefaultShaderProperty.html"
source_sha256: b305869ea2fb9daeeabfd815f1a7445d0da0a0840256dfcf2d1eb1be15df82bd
---

# [MaterialEditor](MaterialEditor.md).DefaultShaderProperty

## Declaration

```csharp
public void DefaultShaderProperty(MaterialProperty prop,
string label);
```

## Declaration

```csharp
public void DefaultShaderProperty(Rect position,
MaterialProperty prop,
string label);
```

### Description

Handles UI for one shader property ignoring any custom drawers.

This is similar to [ShaderProperty](MaterialEditor.ShaderProperty.md) function, except it ignores any custom [MaterialPropertyDrawer](MaterialPropertyDrawer.md) objects.
