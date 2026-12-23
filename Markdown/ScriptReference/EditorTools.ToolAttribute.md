---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolAttribute.html"
source_sha256: 4b195f29d0418678e0ec8cebe9bdc2232341d97da4582b3ea9a70f8e13795089
---

# ToolAttribute

class in
UnityEditor.EditorTools

## Declaration

```csharp

```

### Description

Base class from which [EditorToolAttribute](EditorTools.EditorToolAttribute.md) and [EditorToolContextAttribute](EditorTools.EditorToolContextAttribute.md) inherit.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultPriority](EditorTools.ToolAttribute-defaultPriority.md) | The default value for ToolAttribute.toolPriority and ToolAttribute.variantPriority. Specify a priority lower than this value to display a tool before the default entries, or specify a higher value to display it after the default entries. |

### Properties

| Property | Description |
| --- | --- |
| [allowPersistentTargets](EditorTools.ToolAttribute-allowPersistentTargets.md) | Allows the tool to target persistent objects. This is only compatible with ScriptableObjects. When you develop tools that target persistent objects, let users know whether they're editing an in-scene or a persistent object. |
| [displayName](EditorTools.ToolAttribute-displayName.md) | The name that displays in menus. |
| [group](EditorTools.ToolAttribute-group.md) | Tool groups place logically similar tools under a single header in the Tools Overlay. |
| [targetContext](EditorTools.ToolAttribute-targetContext.md) | If provided, the EditorTool will only be made available when the ToolManager.activeContextType is equal to targetContext. |
| [targetType](EditorTools.ToolAttribute-targetType.md) | Set to the type that this EditorTool or EditorToolContext can edit. Set to null if the tool is not specific to a Component and should be available at any time. |
| [toolPriority](EditorTools.ToolAttribute-toolPriority.md) | Tool priority defines the order that tools are displayed in within the Tools Overlay. |
| [variantGroup](EditorTools.ToolAttribute-variantGroup.md) | Tool variants are used to group logically similar tools into a single button in the Tools Overlay. |
| [variantPriority](EditorTools.ToolAttribute-variantPriority.md) | The variant priority defines the order that tools are displayed in when they are displayed in a ToolAttribute.variantGroup dropdown. |
