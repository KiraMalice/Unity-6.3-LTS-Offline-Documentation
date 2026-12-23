---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchList.GetRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchList.GetRange.html"
source_sha256: dd970fcf92bc97731b6a9e4986df6ca8634106f645e0c0a8e941483c4421ff27
---

# [ISearchList](Search.ISearchList.md).GetRange

## Declaration

```csharp
public IEnumerable<SearchItem> GetRange(int skipCount,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| skipCount | Number of rows to skip at the start of a query. |
| count | Number of items to get from the beginning of the range. |

### Returns

**IEnumerable<SearchItem>**
Search items in the specified range.

### Description

Return a subset of items.
