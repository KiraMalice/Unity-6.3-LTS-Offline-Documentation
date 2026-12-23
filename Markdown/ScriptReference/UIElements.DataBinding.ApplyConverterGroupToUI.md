---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DataBinding.ApplyConverterGroupToUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DataBinding.ApplyConverterGroupToUI.html"
source_sha256: 2551b04507f52c656584600188651a06f926ea6450e500c354effa48926c6a4a
---

# [DataBinding](UIElements.DataBinding.md).ApplyConverterGroupToUI

## Declaration

```csharp
public void ApplyConverterGroupToUI(UIElements.ConverterGroup group);
```

### Parameters

| Parameter | Description |
| --- | --- |
| group | The converter group. |

### Description

Applies a [ConverterGroup](UIElements.ConverterGroup.md) to this binding that will be used when converting data between a
data source to a UI control.

Converter groups can be queried using [ConverterGroups.TryGetConverterGroup](UIElements.ConverterGroups.TryGetConverterGroup.md).
