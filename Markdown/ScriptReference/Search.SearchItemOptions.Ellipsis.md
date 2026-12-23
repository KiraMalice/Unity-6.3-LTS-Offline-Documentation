---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItemOptions.Ellipsis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItemOptions.Ellipsis.html"
source_sha256: a4c55adefaf36a684891bc8042d69ffe6b5183e9b553f30367fed0c28d831446
---

# [SearchItemOptions](Search.SearchItemOptions.md).Ellipsis

## Declaration

```csharp

```

### Description

If the description is longer than the width of the search view, truncates the description and adds an ellipsis.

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
