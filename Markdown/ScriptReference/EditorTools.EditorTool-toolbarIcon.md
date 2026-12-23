---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorTool-toolbarIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorTool-toolbarIcon.html"
source_sha256: f54e997bbe685d2c271cd838469d337ceda133c0b3b37186f8fb0a26f6269529
---

# [EditorTool](EditorTools.EditorTool.md).toolbarIcon

## Declaration

```csharp
public GUIContent toolbarIcon;
```

### Description

The icon and tooltip for this custom editor tool. If this function is not implemented, the toolbar displays the Inspector icon for the target type. If no target type is defined, the toolbar displays the Tool Mode icon.

This property is accessed frequently, so load the icon's [GUIContent](GUIContent.md) in [MonoBehaviour.OnEnable](MonoBehaviour.OnEnable.md).

```csharp
using UnityEditor.EditorTools;
using UnityEngine;

public class ToolbarIconSample : MonoBehaviour {}

[EditorTool("Toolbar Icon Sample Tool", typeof(ToolbarIconSample))]
class ToolbarIconSampleTool : EditorTool
{
    GUIContent m_Icon;

    public override GUIContent toolbarIcon => m_Icon;

    private void OnEnable()
    {
        m_Icon = new GUIContent("Text Icon", "Toolbar Icon Sample Tool tooltip.");
    }

    private void OnDisable()
    {
        m_Icon = null;
    }
}
```
