---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarElement-displayed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarElement-displayed.html"
source_sha256: 5f1c8d64b716ab8ca3f5d7d71ca5ff3f5576b13e6fc709a61ee11567994d13b9
---

# [MainToolbarElement](Toolbars.MainToolbarElement.md).displayed

## Declaration

```csharp
public bool displayed;
```

### Description

Specifies whether the `VisualElement` for this toolbar element should be displayed or not. Set to `True` by default.

This displayed state applies to the `VisualElement` of the toolbar element. To display the visual content when you add a toolbar element to the toolbar set this field to `True`. Set this field to `False` to hide the visual content so that the element doesn't take up any space in the toolbar. This is `True` by default.
