---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IApplyRevertPropertyContextMenuItemProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IApplyRevertPropertyContextMenuItemProvider.html"
source_sha256: 14476b7fcbd92f7a3b1659875f89db625979731973c12cd916452b13f58ae3ba
---

# IApplyRevertPropertyContextMenuItemProvider

interface in
UnityEditor

## Declaration

```csharp

```

### Description

Used to identify a [MonoBehaviour](MonoBehaviour.md) that provides a hook into the apply/revert context menu for Prefabs open in Prefab Mode and non Prefabs.

Any prefab instance with overrides displays Apply/Revert context menu items when a user right clicks on a prefab override property
in the inspector.  
  
 This interface provides an extension hook to that prefab override builtin behaviour for prefabs in edit mode.

### Public Methods

| Method | Description |
| --- | --- |
| [GetSourceName](IApplyRevertPropertyContextMenuItemProvider.GetSourceName.md) | Returns the component specific name to be used in the apply menu item. |
| [GetSourceTerm](IApplyRevertPropertyContextMenuItemProvider.GetSourceTerm.md) | Returns the name of the source term to be used in the apply/revert menu item. |
| [TryGetApplyMethodForFieldName](IApplyRevertPropertyContextMenuItemProvider.TryGetApplyMethodForFieldName.md) | Extension hook for an optional property apply menu item. |
| [TryGetRevertMethodForFieldName](IApplyRevertPropertyContextMenuItemProvider.TryGetRevertMethodForFieldName.md) | Extension hook for an optional property revert menu item. |
