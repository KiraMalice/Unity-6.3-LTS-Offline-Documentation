---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroups.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroups.html"
source_sha256: 56a3f7668c003dfb620f55d20f4264a2ed989a89a20f29875c8638de7d63b45c
---

# ConverterGroups

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Provides a set of static methods to register and use converter groups and registers a set of global converters.
[ConverterGroup](UIElements.ConverterGroup.md).
[DataBinding](UIElements.DataBinding.md).

### Static Methods

| Method | Description |
| --- | --- |
| [RegisterConverterGroup](UIElements.ConverterGroups.RegisterConverterGroup.md) | Registers a converter group by ID. Converter groups can be applied on a binding using local converters. |
| [RegisterGlobalConverter](UIElements.ConverterGroups.RegisterGlobalConverter.md) | Registers a global UI conversion delegate that will be used when converting data between a data source and a UI control. This delegate will be used both when converting data from and to UI. |
| [TryConvert](UIElements.ConverterGroups.TryConvert.md) | Converts the specified value from TSource to TDestination using the registered global converters. |
| [TryGetConverterGroup](UIElements.ConverterGroups.TryGetConverterGroup.md) | Retrieves a converter group by ID. |
| [TrySetValueGlobal](UIElements.ConverterGroups.TrySetValueGlobal.md) | Sets the value of a property at the given path to the given value, using the global converters. |
