---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ConverterGroups.RegisterGlobalConverter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ConverterGroups.RegisterGlobalConverter.html"
source_sha256: 3747467accaad86cbcaeb128f11077717fe0e2fbcb44f621ee4db2d237b7ac03
---

# [ConverterGroups](UIElements.ConverterGroups.md).RegisterGlobalConverter

## Declaration

```csharp
public static void RegisterGlobalConverter(TypeConverter<TSource,TDestination> converter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| converter | The delegate that handles the conversion. |

### Description

Registers a global UI conversion delegate that will be used when converting data between a data source and a
UI control. This delegate will be used both when converting data from and to UI.
