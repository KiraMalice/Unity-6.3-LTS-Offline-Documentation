---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IApplyRevertPropertyContextMenuItemProvider.TryGetApplyMethodForFieldName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IApplyRevertPropertyContextMenuItemProvider.TryGetApplyMethodForFieldName.html"
source_sha256: e04c7b4ac122580d1ef68f2739701c1b966fa4e8ea08e03fbfad635600734c47
---

# [IApplyRevertPropertyContextMenuItemProvider](IApplyRevertPropertyContextMenuItemProvider.md).TryGetApplyMethodForFieldName

## Declaration

```csharp
public bool TryGetApplyMethodForFieldName(SerializedProperty property,
out Action<SerializedProperty> applyMethod);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The property that the user is interacting with. |
| applyMethod | Assign the custom action to be called if the user selects the apply menu command. |

### Returns

**bool**
True, if the apply menu should be shown for the property.

### Description

Extension hook for an optional property apply menu item.

Called as the context menu is being built to retrieve the method to be called (if any) when the user selects the 'apply' menu item. The boolean return value defines if an apply menu item is to be shown.
