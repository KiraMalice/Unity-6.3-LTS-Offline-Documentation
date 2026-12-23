---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchList.Select.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchList.Select.html"
source_sha256: f9027dac65cc222579232fd9f6120d858a703fc3e85581c2890ec97cdeb8f351
---

# [ISearchList](Search.ISearchList.md).Select

## Declaration

```csharp
public IEnumerable<TResult> Select(Func<SearchItem,TResult> selector);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selector | Function used to select what gets returned in the new enumerable list. |

### Returns

**IEnumerable<TResult>**
New enumerable list.

### Description

Enumerate search items and transform them while they are being fetched.
