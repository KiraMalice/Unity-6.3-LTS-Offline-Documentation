---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter.AddOrUpdateMetaInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter.AddOrUpdateMetaInfo.html"
source_sha256: 2f4e49cf27ff38bb124f4ae9bba558a6ef60060e71a7f6b4d10d72da78151fbb
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).AddOrUpdateMetaInfo

## Declaration

```csharp
public Search.IQueryEngineFilter AddOrUpdateMetaInfo(string key,
string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the information. |
| value | The value of the information. |

### Returns

**IQueryEngineFilter**
The current filter.

### Description

Add or update additional information specific to the filter.

You can use this function to add additional information on the filter.

```csharp
// Add a description to the filter
var descriptionKey = "desc";
var descriptionValue = "This filters the objects based on their id.";
var exampleKey = "example";
var exampleValue = "id>10 or id=2";
queryEngine.TryGetFilter("id", out var filter);
filter.AddOrUpdateMetaInfo(descriptionKey, descriptionValue)
    .AddOrUpdateMetaInfo(exampleKey, exampleValue);
```

You can then retrieve that information by accessing the [metaInfo](Search.IQueryEngineFilter-metaInfo.md) property directly.

```csharp
var descriptionKey = "desc";
var allFilters = queryEngine.GetAllFilters();
var filtersWithDescription = allFilters.Where(f => f.metaInfo.ContainsKey(descriptionKey));
```

See [metaInfo](Search.IQueryEngineFilter-metaInfo.md) for a complete example.
