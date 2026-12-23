---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.ApplyMaterialPropertyDrawers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.ApplyMaterialPropertyDrawers.html"
source_sha256: b4fdfee95f7aea04385d78de759f2ce1223b9d5f88b45549652ca7f13dfb11a3
---

# [MaterialEditor](MaterialEditor.md).ApplyMaterialPropertyDrawers

## Declaration

```csharp
public static void ApplyMaterialPropertyDrawers(Material material);
```

## Declaration

```csharp
public static void ApplyMaterialPropertyDrawers(Object[] targets);
```

### Description

Apply initial [MaterialPropertyDrawer](MaterialPropertyDrawer.md) values.

This calls all [MaterialPropertyDrawer.Apply](MaterialPropertyDrawer.Apply.md) functions on all properties that have custom drawers.
