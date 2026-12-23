---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.RemoveFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.RemoveFilter.html"
source_sha256: 78fcb70a2113c3a6ce898c8e10ccd6b304b39dbdc78cc6ddf955988ee2d8b8bb
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).RemoveFilter

## Declaration

```csharp
public void RemoveFilter(string token);
```

## Declaration

```csharp
public void RemoveFilter(Regex token);
```

### Parameters

| Parameter | Description |
| --- | --- |
| token | The identifier of the filter. Typically what precedes the operator in a filter (for example, "id" in "id>=2"). |

### Description

Removes a custom filter.

You will get a warning if you try to remove a non-existent filter.

```csharp
// Remove the filter with token "id"
var token = "id";
queryEngine.RemoveFilter("id");
```

---

## Declaration

```csharp
public void RemoveFilter(Search.IQueryEngineFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filter | The filter object returned by [AddFilter](Search.QueryEngine_1.AddFilter.md). |

### Description

Removes a custom filter.
