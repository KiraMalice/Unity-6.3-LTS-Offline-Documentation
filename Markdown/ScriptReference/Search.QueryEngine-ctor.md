---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine-ctor.html"
source_sha256: 2aa48772bc8b6d301b7cde68256c58764bbf816a6c9b34e6648e79cae55473f2
---

# QueryEngine Constructor

## Declaration

```csharp
public QueryEngine();
```

## Declaration

```csharp
public QueryEngine(bool validateFilters);
```

## Declaration

```csharp
public QueryEngine(Search.QueryValidationOptions validationOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| validateFilters | Indicates if the engine must validate filters when parsing the query. |
| validationOptions | The validation options to use in this engine. |

### Description

Construct a new QueryEngine.
