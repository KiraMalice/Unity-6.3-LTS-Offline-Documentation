---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorTool.OnToolGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorTool.OnToolGUI.html"
source_sha256: 4344c4d59e2f66e30360142ffa7f7424973d31e65850fe9eb6818e90734404a6
---

# [EditorTool](EditorTools.EditorTool.md).OnToolGUI

## Declaration

```csharp
public void OnToolGUI(EditorWindow window);
```

### Parameters

| Parameter | Description |
| --- | --- |
| window | The window that is displaying the custom editor tool. |

### Description

Use this method to implement a custom editor tool.

This method is called for each window where the custom editor tool is active. If the custom editor tool is subscribed to SceneView.onSceneGUIDelegate, use this method to replace the callback. The onSceneGUIDelegate method is called for every open SceneView.
