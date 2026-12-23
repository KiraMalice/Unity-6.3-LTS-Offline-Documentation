---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.CreationToolsGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.CreationToolsGroup.html"
source_sha256: 5a1291eaeec991926bf1f6a4ec496a421fd91195666b4bf4351585f24fdf1d19
---

# CreationToolsGroup

class in
UnityEditor.EditorTools

## Declaration

```csharp

```

### Description

This class represents the creation tools group. Pass this class’s type to the [ToolAttribute.group](EditorTools.ToolAttribute-group.md) parameter to place your [EditorTool](EditorTools.EditorTool.md) button in the built-in creation tools group in the Tools overlay.

Only tools that create new objects and/or data in the Scene View should be registered to this group.

```csharp
using UnityEditor.EditorTools;

// Register Editor Tool as a creation tool
[EditorTool("Custom Creation Tool", group = typeof(CreationToolsGroup))]
public class CustomCreationTool : EditorTool { }
```
