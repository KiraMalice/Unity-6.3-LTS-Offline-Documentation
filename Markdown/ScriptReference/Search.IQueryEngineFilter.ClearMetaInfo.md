---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter.ClearMetaInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter.ClearMetaInfo.html"
source_sha256: 453e9c9d97add8cbaab99fe0234f04899e95f695c0fab3a13200167dda00e386
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).ClearMetaInfo

## Declaration

```csharp
public Search.IQueryEngineFilter ClearMetaInfo();
```

### Returns

**IQueryEngineFilter**
The current filter.

### Description

Removes all additional information specific to the filter.

```csharp
filter.ClearMetaInfo();
var filtersWithMetaInfo = queryEngine.GetAllFilters().Where(f => f.metaInfo.Count > 0);
Debug.Assert(!filtersWithMetaInfo.Contains(filter), "Filter \"id\" should not have any meta info.");
```
