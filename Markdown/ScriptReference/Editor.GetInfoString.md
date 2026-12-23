---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.GetInfoString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.GetInfoString.html"
source_sha256: 0a188e204f2aa9b8ff8e30d06aa07483e1a95e5f74ec401fcd496aebe5db8166
---

# [Editor](Editor.md).GetInfoString

## Declaration

```csharp
public string GetInfoString();
```

### Description

Implement this method to show asset information on top of the asset preview.

You will also have to implement [HasPreviewGUI](Editor.HasPreviewGUI.md) and [OnPreviewGUI](Editor.OnPreviewGUI.md) in addition to this method.
The default implementation just returns an empty string, which disables the feature.  
  
**Note:** Inspector previews are limited to the primary editor of persistent objects (assets). For example, GameObjectInspector, MaterialEditor, TextureInspector, and so on.
This means that it is currently not possible for a component to have its own inspector preview.
