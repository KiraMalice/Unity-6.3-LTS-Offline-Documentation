---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorTool.IsAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorTool.IsAvailable.html"
source_sha256: f2d5159a3fca41306476a9e9512f826ad8a50992b8113102c61209ef3e7de1db
---

# [EditorTool](EditorTools.EditorTool.md).IsAvailable

## Declaration

```csharp
public bool IsAvailable();
```

### Returns

**bool**
Returns true if the custom editor tool is available. Returns false otherwise.

### Description

Checks whether the custom editor tool is available based on the state of the editor. Unavailable tools are displayed as disabled in the Scene view's Tools overlay.

Refer to[ToolManager.RefreshAvailableTools](EditorTools.ToolManager.RefreshAvailableTools.md) for an example.
