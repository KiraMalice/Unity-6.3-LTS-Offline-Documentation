---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DataBinding.ApplyConverterGroupToSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DataBinding.ApplyConverterGroupToSource.html"
source_sha256: 56a8bfde534042942c298f43bbd708c1f6b0f2761f01bbec13c1ac21bcbd228d
---

# [DataBinding](UIElements.DataBinding.md).ApplyConverterGroupToSource

## Declaration

```csharp
public void ApplyConverterGroupToSource(UIElements.ConverterGroup group);
```

### Parameters

| Parameter | Description |
| --- | --- |
| group | The converter group. |

### Description

Applies a [ConverterGroup](UIElements.ConverterGroup.md) to this binding that will be used when converting data between a
UI control to a data source.

Converter groups can be queried using [ConverterGroups.TryGetConverterGroup](UIElements.ConverterGroups.TryGetConverterGroup.md).
