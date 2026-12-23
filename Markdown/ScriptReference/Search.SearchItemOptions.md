---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItemOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItemOptions.html"
source_sha256: 5bbc597647e762589922776b7b9e75f211c533b2508d0215cea3d687ee1c93d0
---

# SearchItemOptions

enumeration

## Declaration

```csharp

```

### Description

Indicates how the search item description needs to be formatted when presented to the user.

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

### Properties

| Property | Description |
| --- | --- |
| [None](Search.SearchItemOptions.None.md) | Uses default description. |
| [Ellipsis](Search.SearchItemOptions.Ellipsis.md) | If the description is longer than the width of the search view, truncates the description and adds an ellipsis. |
| [RightToLeft](Search.SearchItemOptions.RightToLeft.md) | If the description is longer than the search view, keeps the last characters. |
| [Highlight](Search.SearchItemOptions.Highlight.md) | Highlights parts of the description that match the Search Query. |
| [FuzzyHighlight](Search.SearchItemOptions.FuzzyHighlight.md) | Highlights parts of the description that match the Fuzzy Search Query. |
| [Compacted](Search.SearchItemOptions.Compacted.md) | Uses Label instead of description for shorter display. |
| [AlwaysRefresh](Search.SearchItemOptions.AlwaysRefresh.md) | Indicates that the item will always be refreshed. |
| [FullDescription](Search.SearchItemOptions.FullDescription.md) | The item description that is displayed in full mode. This is usually the case when the description is displayed in the Preview Inspector as opposed to the Result View. |
| [CustomAction](Search.SearchItemOptions.CustomAction.md) | Indicates that the item is used as a built-in or custom user action that should always be displayed on top of result views. |
