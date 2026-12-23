---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IApplyRevertPropertyContextMenuItemProvider.TryGetRevertMethodForFieldName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IApplyRevertPropertyContextMenuItemProvider.TryGetRevertMethodForFieldName.html"
source_sha256: 6357a5b35aad4c52981f99f1d54e825c2a17c03f78a374e1ae69fcb6d064a26a
---

# [IApplyRevertPropertyContextMenuItemProvider](IApplyRevertPropertyContextMenuItemProvider.md).TryGetRevertMethodForFieldName

## Declaration

```csharp
public bool TryGetRevertMethodForFieldName(SerializedProperty property,
out Action<SerializedProperty> revertMethod);
```

### Parameters

| Parameter | Description |
| --- | --- |
| revertMethod | Assign the custom action to be called if the user selects the revert menu command. |
| property | The property that the user is interacting with. |

### Returns

**bool**
True, if the revert menu should be shown for the property.

### Description

Extension hook for an optional property revert menu item.

Called as the context menu is being built to retrieve the method to be called (if any) when the user select the 'revert' menu item. The boolean return value defines if a revert menu item is to be shown.
