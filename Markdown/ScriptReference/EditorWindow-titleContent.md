---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-titleContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-titleContent.html"
source_sha256: e4e772615f8e642f7ec0e412dcfd142d8c41e0217ef76d504fec4f274899f3e5
---

# [EditorWindow](EditorWindow.md).titleContent

## Declaration

```csharp
public GUIContent titleContent;
```

### Description

The GUIContent used for drawing the title of EditorWindows.

The icon of `titleContent` will be shown as the tab icon when the window is docked. It is recommended to set it in OnEnable (and not in the constructor) if an icon is used.
