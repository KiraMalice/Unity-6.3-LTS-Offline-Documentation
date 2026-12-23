---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.GetLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.GetLabel.html"
source_sha256: 027a54be085b70098cc366cc48d77096467a1f55ae80d804ff81fadffe92abfb
---

# [SearchItem](Search.SearchItem.md).GetLabel

## Declaration

```csharp
public string GetLabel(Search.SearchContext context,
bool stripHTML);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Any search context for the item search provider. |
| stripHTML | True if any HTML tags should be dropped. |

### Returns

**string**
The search item label.

### Description

Fetch and format label.
