---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.GetPreviewTitle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.GetPreviewTitle.html"
source_sha256: ec8c7deea75ba5447e93087cb56202ad7ea2ddf0241cde95a6ef6416e764cdf6
---

# [Editor](Editor.md).GetPreviewTitle

## Declaration

```csharp
public GUIContent GetPreviewTitle();
```

### Description

Override this method if you want to change the label of the Preview area.

If null is returned the default text "Preview" will be used.  
  
**Note:** Inspector previews are limited to the primary editor of persistent objects (assets), e.g., GameObjectInspector, MaterialEditor, TextureInspector.
This means that it is currently not possible for a component to have its own inspector preview.
