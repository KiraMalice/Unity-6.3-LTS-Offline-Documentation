---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem-ctor.html"
source_sha256: 57a9009e6f74cc289ddff45561f9df16955974d4ab9d23ab3e69ffb96393a1b8
---

# SearchItem Constructor

## Declaration

```csharp
public SearchItem(string _id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| \_id | Unique ID of the SearchItem. |

### Description

Construct a search item. A search item needs to have at least a unique ID for a given search query.

SearchItem are generally created using the [SearchProvider.CreateItem](Search.SearchProvider.CreateItem.md) function.
See [SearchItem](Search.SearchItem.md) for example of items creation.
