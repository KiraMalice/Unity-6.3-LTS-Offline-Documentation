---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/search-logs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/search-logs.html"
source_sha256: c02557661ee549ad6f5a568fc22e8a55af3011ca64dc42241e9b3b5127af938c
---

# Search logs

The Logs search provider searches the Unity Editor logs.

## Query syntax

Provider token: `log:`

Query example: Searches the logs for the text `adpative`.

```
log: adaptive
```

## Provider filters

The Logs provider has no additional filters.

## Results

**Search** window tab: **Logs**.

## Actions

The context menu for the Logs search provider includes the following actions:

| Action | Description |
| --- | --- |
| **Copy to clipboard** | Copies the log message to the clipboard. This is the default double-click action. To change the default action, refer to [Search preferences](preferences-search.md). |
| **Open** | Opens the log file in your operating system’s file browser. |

## Additional resources

- [Log files reference](log-files.md)
- [Visual query builder reference](search-visual-query.md)
- [Textual query references](search-textual-query.md)
- [Activate and deactivate search providers](search-manage-providers.md)
- [Search query operators](search-query-operators.md)
