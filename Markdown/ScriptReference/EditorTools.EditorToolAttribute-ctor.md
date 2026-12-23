---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolAttribute-ctor.html"
source_sha256: d118d404ef6ef476ba22870b6e63a14198cbeb5fd3c1aff243ff17522bf76844
---

# EditorToolAttribute Constructor

## Declaration

```csharp
public EditorToolAttribute(string displayName,
Type componentToolTarget,
Type editorToolContext);
```

## Declaration

```csharp
public EditorToolAttribute(string displayName,
Type componentToolTarget);
```

## Declaration

```csharp
public EditorToolAttribute(string displayName,
Type componentToolTarget,
Type editorToolContext,
Type variantGroup);
```

## Declaration

```csharp
public EditorToolAttribute(string displayName,
Type componentToolTarget,
Type editorToolContext,
int toolPriority,
Type variantGroup);
```

## Declaration

```csharp
public EditorToolAttribute(string displayName,
Type componentToolTarget,
Type editorToolContext,
int toolPriority,
Type variantGroup,
int variantPriority);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayName | The name to display in menus. |
| componentToolTarget | The type this tool can edit. Set to null if the tool is not a [Component](Component.md) tool. |
| editorToolContext | The [EditorToolContext](EditorTools.EditorToolContext.md) type that this tool relates to. When an [EditorTool](EditorTools.EditorTool.md) defines an `editorToolContext` scope, the tool is not shown in menus and must be activated by the [EditorToolContext.ResolveTool](EditorTools.EditorToolContext.ResolveTool.md) method. |
| toolPriority | The order to display tools in the Tools overlay in. Refer to [ToolAttribute.toolPriority](EditorTools.ToolAttribute-toolPriority.md). |
| variantGroup | The tool variant group to assign the tool to in the Tools overlay. Tool variants are used to group similar tools into a single button in the Tools overlay. Refer to [ToolAttribute.variantGroup](EditorTools.ToolAttribute-variantGroup.md). |
| variantPriority | The variant priority defines the order that tools are displayed in when they are displayed in a [ToolAttribute.variantGroup](EditorTools.ToolAttribute-variantGroup.md) dropdown. |

### Description

Registers an [EditorTool](EditorTools.EditorTool.md) as either a Global tool or a [CustomEditor](CustomEditor.md) tool.

A Global tool is always available in the toolbar menu. A [CustomEditor](CustomEditor.md) tool is only available when the current selection contains a matching target type.
