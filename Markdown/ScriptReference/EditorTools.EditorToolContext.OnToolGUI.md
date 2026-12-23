---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContext.OnToolGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContext.OnToolGUI.html"
source_sha256: 07c595c32c5d950a6383feec446056356a350c45b4ee0e55289069541c774b5c
---

# [EditorToolContext](EditorTools.EditorToolContext.md).OnToolGUI

## Declaration

```csharp
public void OnToolGUI(EditorWindow window);
```

### Parameters

| Parameter | Description |
| --- | --- |
| window | The window that is displaying the active [EditorTool](EditorTools.EditorTool.md). |

### Description

Implements any common functionality for the set of manipulation tools available for this context.

Unity calls this method for each window where the current editor tool is active.
