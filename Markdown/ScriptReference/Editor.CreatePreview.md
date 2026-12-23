---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.CreatePreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.CreatePreview.html"
source_sha256: f9d3c4a5604c0c7e6146b5c3ef29962b7181e66f1b05a13a2b9c867424ad3db5
---

# [Editor](Editor.md).CreatePreview

## Declaration

```csharp
public UIElements.VisualElement CreatePreview(UIElements.VisualElement inspectorPreviewWindow);
```

### Description

Implement this method to make a custom UIElements inspector preview.

Inside this method, you can create your own custom UIElements inspector preview for a specific object type.  
  
**Note:** This function has to be overridden in order to work.
