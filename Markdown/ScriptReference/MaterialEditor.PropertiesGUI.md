---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.PropertiesGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.PropertiesGUI.html"
source_sha256: 7ed0ca1b4eb1cb5c68150c25c98d9fa6fd447a727dd2e7afc9ca6b6fd53fc54d
---

# [MaterialEditor](MaterialEditor.md).PropertiesGUI

## Declaration

```csharp
public bool PropertiesGUI();
```

### Returns

**bool**
Returns true if any value was changed.

### Description

Render the standard material properties. This method will either render properties using a [ShaderGUI](ShaderGUI.md) instance if found otherwise it uses [PropertiesDefaultGUI](MaterialEditor.PropertiesDefaultGUI.md).
