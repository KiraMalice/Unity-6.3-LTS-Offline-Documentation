---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.MatchSearchGroups.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.MatchSearchGroups.html"
source_sha256: cc3aa4fef7a3853a8bb4e930a38a8b74d7ead30b92fd21659781ee86279f3e68
---

# [SearchUtils](Search.SearchUtils.md).MatchSearchGroups

## Declaration

```csharp
public static bool MatchSearchGroups(Search.SearchContext context,
string content,
bool ignoreCase);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Search context containing the searchQuery that search tries to match. |
| content | String content that is tokenized and used to match the search query. |
| ignoreCase | Perform matching while ignoring letter casing. |

### Returns

**bool**
If a match has occurred.

### Description

Helper function to match a string against the SearchContext. This will try to match the search query against each token of content (similar to the AddComponent menu workflow).

```csharp
private static IEnumerable<SearchItem> SearchLogs(SearchContext context, SearchProvider provider)
{
    lock (s_Logs)
    {
        if (!s_Initialized)
        {
            s_Initialized = true;
            Application.logMessageReceived -= HandleLog;
            Application.logMessageReceived += HandleLog;
        }
        for (int logIndex = 0; logIndex < s_Logs.Count; ++logIndex)
            yield return SearchLogEntry(context, provider, s_Logs[logIndex]);
    }
}
```
