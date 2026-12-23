---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1-ctor.html"
source_sha256: a496014882f51c6de5a69e73e835124b2ff0359b6f562e895a97622ee374fb2e
---

# QueryEngine<T0> Constructor

## Declaration

```csharp
public QueryEngine<T0>();
```

## Declaration

```csharp
public QueryEngine<T0>(bool validateFilters);
```

## Declaration

```csharp
public QueryEngine<T0>(Search.QueryValidationOptions validationOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| validateFilters | Indicates if the engine must validate filters when parsing the query. |
| validationOptions | The validation options to use in this engine. |

### Description

Constructs a new QueryEngine.
