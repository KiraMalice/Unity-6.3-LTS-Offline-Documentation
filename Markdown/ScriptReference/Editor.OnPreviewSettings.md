---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.OnPreviewSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.OnPreviewSettings.html"
source_sha256: e0dae94b7ea03a25ccc0b98bba4c82ada1cb2aeec57ca1dd7f935bda52733908
---

# [Editor](Editor.md).OnPreviewSettings

## Declaration

```csharp
public void OnPreviewSettings();
```

### Description

Override this method if you want to show custom controls in the preview header.

The default implementation is a no-op.  
  
**Note:** Inspector previews are limited to the primary editor of persistent objects (assets), e.g., GameObjectInspector, MaterialEditor, TextureInspector.
This means that it is currently not possible for a component to have its own inspector preview.
