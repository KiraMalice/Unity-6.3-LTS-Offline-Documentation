---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyDrawer.Apply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyDrawer.Apply.html"
source_sha256: 485e353cfa025438a118cfb37cb340d221ff4fc8e206b6f9fb2c18aadfe97c24
---

# [MaterialPropertyDrawer](MaterialPropertyDrawer.md).Apply

## Declaration

```csharp
public void Apply(MaterialProperty prop);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prop | The [MaterialProperty](MaterialProperty.md) to apply values for. |

### Description

Apply extra initial values to the material.

This function is called in all property drawers when a new material is created, or a shader is changed on an existing material. This lets the property drawers apply any extra values to the materials, for example to setup shader keywords.  
  
Note that if you change a property by assigning a value to it, Apply() is not called automatically. If you have any extra setup you need it to do, you should call it yourself.
