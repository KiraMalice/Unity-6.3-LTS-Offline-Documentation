---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolAttribute-group.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolAttribute-group.html"
source_sha256: d83c69b3f80e177d0e28447b7ecc29d2c7c1cacb51812425588b8a3ad53591cc
---

# [ToolAttribute](EditorTools.ToolAttribute.md).group

## Declaration

```csharp
public Type group;
```

### Description

Tool groups place logically similar tools under a single header in the Tools Overlay.

Use Tool groups when tools that have different [ToolAttribute.targetType](EditorTools.ToolAttribute-targetType.md) need to stay together in the Tools Overlay. Otherwise, they're grouped by their scope: built-in, additional built-in, global, and component.

```csharp
using UnityEngine;
using UnityEditor.EditorTools;

namespace ToolGroupsExample
{
    // Group A
    [Icon("Assets/ToolGroupA.png")]
    public class ToolGroup_A {}

    [EditorTool("Tool A (Group A)", typeof(Transform), group = typeof(ToolGroup_A))]
    public class ToolA_GroupA : EditorTool {}

    [EditorTool("Tool B (Group A)", typeof(BoxCollider), group = typeof(ToolGroup_A))]
    public class ToolB_GroupA : EditorTool {}

    // Group B
    [Icon("Assets/ToolGroupB.png")]
    public class ToolGroup_B {}

    [EditorTool("Tool A (Group B)", typeof(MeshRenderer), group = typeof(ToolGroup_B))]
    public class ToolA_GroupB : EditorTool {}

    [EditorTool("Tool B (Group B)", typeof(SphereCollider), group = typeof(ToolGroup_B))]
    public class ToolB_GroupB : EditorTool {}

    // Global
    [EditorTool("Tool C (Global - Ungrouped)")]
    public class ToolC_Global : EditorTool {}

    // Component
    [EditorTool("Tool D (Component - Ungrouped)", typeof(Transform))]
    public class ToolD_Ungrouped : EditorTool {}
}
```
