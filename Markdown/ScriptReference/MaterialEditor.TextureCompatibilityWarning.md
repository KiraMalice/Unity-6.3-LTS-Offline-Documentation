---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TextureCompatibilityWarning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TextureCompatibilityWarning.html"
source_sha256: 7af7a7c5e27209a4224b982a81aed1267b8ef2d4b64ce2cefecc0da10abe001a
---

# [MaterialEditor](MaterialEditor.md).TextureCompatibilityWarning

## Declaration

```csharp
public void TextureCompatibilityWarning(MaterialProperty prop);
```

### Parameters

| Parameter | Description |
| --- | --- |
| prop | The texture property to check and display warning for, if necessary. |

### Description

Checks if particular property has incorrect type of texture specified by the material, displays appropriate warning and suggests the user to automatically fix the problem.

The warning box is shown using GUILayout so it is recommended to call this method right after the property.
