---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderGUI.OnMaterialPreviewGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderGUI.OnMaterialPreviewGUI.html"
source_sha256: 6468975a78e46ed8a7c48eda94b4dfc852cbdf64e21900996c47342b9d1f5662
---

# [ShaderGUI](ShaderGUI.md).OnMaterialPreviewGUI

## Declaration

```csharp
public void OnMaterialPreviewGUI(MaterialEditor materialEditor,
Rect r,
GUIStyle background);
```

### Parameters

| Parameter | Description |
| --- | --- |
| materialEditor | The MaterialEditor that are calling this method (the 'owner'). |
| r | Preview rect. |
| background | Style for the background. |

### Description

Override for extending the rendering of the Preview area or completly replace the preview (by not calling base.OnMaterialPreviewGUI).
