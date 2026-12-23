---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContextAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContextAttribute.html"
source_sha256: dfb5c3659863ac59f2eb450d4ff2f9ad045112beb6e8f408bfe1a10d10234ec2
---

# EditorToolContextAttribute

class in
UnityEditor.EditorTools

/

Inherits from:[EditorTools.ToolAttribute](EditorTools.ToolAttribute.md)

## Declaration

```csharp

```

### Description

Registers an [EditorToolContext](EditorTools.EditorToolContext.md) as either a global context or a [Component](Component.md) context for a specific target type.

A Global tool context is always available in the toolbar menu. A [Component](Component.md) tool context is only available when the current selection contains a matching target type.

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorToolContextAttribute](EditorTools.EditorToolContextAttribute-ctor.md) | Registers an EditorToolContext as either a global tool context or a Component tool context. |

### Inherited Members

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
