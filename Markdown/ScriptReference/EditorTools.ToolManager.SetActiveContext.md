---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolManager.SetActiveContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolManager.SetActiveContext.html"
source_sha256: 7414c2ed08105edd0bf1f59dc05a0c2f9ba3900c57292f204bedef49cd174691
---

# [ToolManager](EditorTools.ToolManager.md).SetActiveContext

## Declaration

```csharp
public static void SetActiveContext(Type context);
```

## Declaration

```csharp
public static void SetActiveContext();
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The [EditorToolContext](EditorTools.EditorToolContext.md) type to be set as the active tool. |

### Description

Sets the active [EditorToolContext](EditorTools.EditorToolContext.md).

To restore the manipulation tools to their default behavior, pass [GameObjectToolContext](EditorTools.GameObjectToolContext.md) or null to the [context](EditorTools.ToolManager-context.md) argument.
