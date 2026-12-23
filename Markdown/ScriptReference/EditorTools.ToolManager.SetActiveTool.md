---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolManager.SetActiveTool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolManager.SetActiveTool.html"
source_sha256: 1c5694e6f6a15c1376f1a4a1963e5bdef448bbfe287d08aba24e0dc4e1e7f989
---

# [ToolManager](EditorTools.ToolManager.md).SetActiveTool

## Declaration

```csharp
public static void SetActiveTool();
```

## Declaration

```csharp
public static void SetActiveTool(Type type);
```

## Declaration

```csharp
public static void SetActiveTool(EditorTools.EditorTool tool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The [EditorTool](EditorTools.EditorTool.md) type to set as the active tool. |
| tool | The [EditorTool](EditorTools.EditorTool.md) instance to set as the active tool. |

### Description

Sets the active [EditorTool](EditorTools.EditorTool.md).

To set a built-in tool, such as Move, Rotate, or Scale, to active, use [Tools.current](Tools-current.md) instead.

```csharp
using UnityEditor;
using UnityEditor.EditorTools;
using UnityEngine;

class ToolToSetActive : EditorTool
{
    [MenuItem("Tools/Set Active Tool Type")]
    static void SetActiveToolExample()
    {
        ToolManager.SetActiveTool<ToolToSetActive>();
    }

    Vector3 m_Position;

    public override void OnToolGUI(EditorWindow window)
    {
        m_Position = Handles.PositionHandle(m_Position, Quaternion.identity);
        Debug.Log(m_Position);
    }
}
```
