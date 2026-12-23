---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IApplyRevertPropertyContextMenuItemProvider.GetSourceName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IApplyRevertPropertyContextMenuItemProvider.GetSourceName.html"
source_sha256: a849ce4a665703fa0ac39b83870e94b4a3092242df34197a16f3b22e25257633
---

# [IApplyRevertPropertyContextMenuItemProvider](IApplyRevertPropertyContextMenuItemProvider.md).GetSourceName

## Declaration

```csharp
public string GetSourceName(Component comp);
```

### Parameters

| Parameter | Description |
| --- | --- |
| comp | The component of interest. |

### Returns

**string**
A string containing the name.

### Description

Returns the component specific name to be used in the apply menu item.

The component specific name is shown in the apply menu item texts to describe the object specific name of the target of the operation:
the apply item text is defined as "Apply override to '{SourceName}' {SourceTerm}".
