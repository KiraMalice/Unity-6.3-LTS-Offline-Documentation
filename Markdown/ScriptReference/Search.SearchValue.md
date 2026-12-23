---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchValue.html"
source_sha256: a3701b7a4b2d25c0a58734acd2db3ad8a6c754aef1a92b4137d17c20eef2bdab
---

# SearchValue

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

[SearchValue](Search.SearchValue.md) is used to extend a [QueryEngine](Search.QueryEngine.md) with custom type parsers and filter operators to search results by value.

A [SearchValue](Search.SearchValue.md) is a structure that can hold a value of any type defined in [SearchValue.ValueType](Search.SearchValue.ValueType.md).
You can use this structure to add filtering capabilities to any [QueryEngine](Search.QueryEngine.md) for all the types supported in [SearchValue.ValueType](Search.SearchValue.ValueType.md). See [SearchValue.SetupEngine](Search.SearchValue.SetupEngine.md) for more details.

### Static Properties

| Property | Description |
| --- | --- |
| [invalid](Search.SearchValue-invalid.md) | Represent an invalid search value. |

### Properties

| Property | Description |
| --- | --- |
| [boolean](Search.SearchValue-boolean.md) | Boolean value. |
| [floatNumber](Search.SearchValue-floatNumber.md) | Number value. |
| [text](Search.SearchValue-text.md) | Text representation of the value. |
| [type](Search.SearchValue-type.md) | Indicates the concrete type of the search value. |
| [valid](Search.SearchValue-valid.md) | Indicates if the search value is valid. |

### Static Methods

| Method | Description |
| --- | --- |
| [SetupEngine](Search.SearchValue.SetupEngine.md) | Extend a QueryEngine to work with SearchValues. |
