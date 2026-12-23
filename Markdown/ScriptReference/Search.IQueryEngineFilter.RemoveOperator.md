---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter.RemoveOperator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter.RemoveOperator.html"
source_sha256: 35266c8e894fbb930da7065fe3c2709cda2ac655a672f5b455d705e3548284ec
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).RemoveOperator

## Declaration

```csharp
public Search.IQueryEngineFilter RemoveOperator(string op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | The operator identifier. |

### Returns

**IQueryEngineFilter**
The current filter.

### Description

Remove a custom operator specific to the filter.

This removes a custom operator that is specific to this filter. When removed, it will no longer override the default operators of the [QueryEngine](Search.QueryEngine_1.md).
