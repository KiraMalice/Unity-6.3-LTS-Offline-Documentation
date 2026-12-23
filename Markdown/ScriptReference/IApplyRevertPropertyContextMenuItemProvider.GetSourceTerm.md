---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IApplyRevertPropertyContextMenuItemProvider.GetSourceTerm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IApplyRevertPropertyContextMenuItemProvider.GetSourceTerm.html"
source_sha256: c538a2a8504a91c2b61ae8822b5e6598280fe46d6a50b2ab08917d00bbd236c9
---

# [IApplyRevertPropertyContextMenuItemProvider](IApplyRevertPropertyContextMenuItemProvider.md).GetSourceTerm

## Declaration

```csharp
public string GetSourceTerm();
```

### Returns

**string**
A string containing the name of the source term.

### Description

Returns the name of the source term to be used in the apply/revert menu item.

The source term is shown in the apply and revert menu item texts to describe the target of the operation. For example, in the case of the revert menu item,
the text would be defined as "Revert {SourceTerm} override".
