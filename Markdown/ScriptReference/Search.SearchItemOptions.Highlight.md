---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItemOptions.Highlight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItemOptions.Highlight.html"
source_sha256: cce36ea37c85fe24ed4d672063ebcccdebd29965f87129901bcd2d71196520b2
---

# [SearchItemOptions](Search.SearchItemOptions.md).Highlight

## Declaration

```csharp

```

### Description

Highlights parts of the description that match the Search Query.

```csharp
private static SearchItem SearchLogEntry(SearchContext context, SearchProvider provider, LogEntry logEntry)
{
    if (!SearchUtils.MatchSearchGroups(context, logEntry.msgLowerCased, true))
        return null;

    var logItem = provider.CreateItem(context, logEntry.id, ~logEntry.lineNumber, logEntry.msg, null, null, logEntry);
    logItem.options = SearchItemOptions.Ellipsis | SearchItemOptions.RightToLeft | SearchItemOptions.Highlight;
    return logItem;
}
```
