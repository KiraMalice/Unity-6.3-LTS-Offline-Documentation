---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter.RemoveMetaInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter.RemoveMetaInfo.html"
source_sha256: 5a6ed723d2063362b70cf31483311a1c980c960b2cad069b81cb012aeb5bb2f4
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).RemoveMetaInfo

## Declaration

```csharp
public Search.IQueryEngineFilter RemoveMetaInfo(string key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the information. |

### Returns

**IQueryEngineFilter**
The current filter.

### Description

Remove information on the filter.

You can use this function to remove additional information that is no longer needed.

```csharp
var descriptionMetaInfoKey = "desc";
filter.RemoveMetaInfo(descriptionMetaInfoKey);
```

See [metaInfo](Search.IQueryEngineFilter-metaInfo.md) for a complete example.
