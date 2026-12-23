---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroups.RegisterConverterGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroups.RegisterConverterGroup.html"
source_sha256: a4344177a001581b6de3632f7464827ae629164ad70e34671b561cdc14240092
---

# [ConverterGroups](UIElements.ConverterGroups.md).RegisterConverterGroup

## Declaration

```csharp
public static void RegisterConverterGroup(UIElements.ConverterGroup converterGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| converterGroup | The converter group to register. |

### Description

Registers a converter group by ID. Converter groups can be applied on a binding using local converters.

You can apply a converter group in a [DataBinding](UIElements.DataBinding.md) UXML with the `source-to-ui-converters` or
`ui-to-source-converters` attributes.
