---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItemOptions.RightToLeft.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItemOptions.RightToLeft.html"
source_sha256: 9a45db999594a2a35ac77b88ff059c34292a35f47c4bc6d505300b328ef29ce2
---

# [SearchItemOptions](Search.SearchItemOptions.md).RightToLeft

## Declaration

```csharp

```

### Description

If the description is longer than the search view, keeps the last characters.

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
