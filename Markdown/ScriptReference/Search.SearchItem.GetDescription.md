---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.GetDescription.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.GetDescription.html"
source_sha256: 1814667415c8333ed153e67f956ef64d4d9cd089c19f392108b94f13c079cc79
---

# [SearchItem](Search.SearchItem.md).GetDescription

## Declaration

```csharp
public string GetDescription(Search.SearchContext context,
bool stripHTML);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Any search context for the item search provider. |
| stripHTML | True if any HTML tags should be dropped (if the control does not support HTML). |

### Returns

**string**
The search item description.

### Description

Fetch and format description.
