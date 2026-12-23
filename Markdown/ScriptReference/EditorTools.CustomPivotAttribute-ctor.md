---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.CustomPivotAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.CustomPivotAttribute-ctor.html"
source_sha256: 00877a98367ac2006394856e55f28e62b7483eba950fa35704d73ed4bf58fd77
---

# [CustomPivotAttribute](EditorTools.CustomPivotAttribute.md).CustomPivotAttribute Constructor

## Declaration

```csharp
public CustomPivotAttribute(string displayName,
Type targetTool,
Type targetToolContext);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| displayName | The name to display in the Editor's UI for this pivot setting. |
| targetTool | If provided, the pivot setting is only available when the [ToolManager.activeToolType](EditorTools.ToolManager-activeToolType.md) is equal to targetTool. |
| targetToolContext | If provided, the pivot setting is only available when the [ToolManager.activeContextType](EditorTools.ToolManager-activeContextType.md) is equal to targetToolContext. |

### Description

Registers a [CustomPivotMode](CustomPivotMode.md) or [CustomPivotRotation](CustomPivotRotation.md) as an additional option to the Editor's built-in pivot mode or rotation settings.
