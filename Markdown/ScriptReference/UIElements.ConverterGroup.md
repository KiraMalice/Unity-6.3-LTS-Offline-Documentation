---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroup.html"
source_sha256: e9b46650c05ac8221772d70cd6951310cc5b66de2a75b44880d8558d054b43e1
---

# ConverterGroup

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

A type to hold information about a conversion registry used locally on bindings.

You can apply converter groups on a [DataBinding](UIElements.DataBinding.md) in UXML with the `source-to-ui-converters` or
`ui-to-source-converters` attributes or in C# script with the [DataBinding.ApplyConverterGroupToSource](UIElements.DataBinding.ApplyConverterGroupToSource.md) or
[DataBinding.ApplyConverterGroupToUI](UIElements.DataBinding.ApplyConverterGroupToUI.md) methods.

### Properties

| Property | Description |
| --- | --- |
| [description](UIElements.ConverterGroup-description.md) | Optional description for a converter group ID that may include information about what this group contains or is used for, to be displayed to users to assist while authoring. |
| [displayName](UIElements.ConverterGroup-displayName.md) | Optional and alternative name for a converter group ID, to be displayed to users to assist while authoring. |
| [id](UIElements.ConverterGroup-id.md) | The group id. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ConverterGroup](UIElements.ConverterGroup-ctor.md) | Creates a ConverterGroup. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddConverter](UIElements.ConverterGroup.AddConverter.md) | Adds a converter to the group. |
| [TryConvert](UIElements.ConverterGroup.TryConvert.md) | Converts the specified value from TSource to TDestination using only the converter group. |
| [TrySetValue](UIElements.ConverterGroup.TrySetValue.md) | Sets the value of a property at the given path to the given value, using this converter group or the global ones. |
