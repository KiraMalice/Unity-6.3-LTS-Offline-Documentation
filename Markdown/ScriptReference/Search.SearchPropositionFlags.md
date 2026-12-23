---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchPropositionFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchPropositionFlags.html"
source_sha256: b131f74f38d6ecf5e997e0aff552b0f65425ac232a0c35938e6c155aa319ab22
---

# SearchPropositionFlags

enumeration

## Declaration

```csharp

```

### Description

The search proposition flags are used to give additional context to the search proposition.

These flags are also used with [SearchPropositionOptions](Search.SearchPropositionOptions.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Search.SearchPropositionFlags.None.md) | Indicates no flags are used. |
| [FilterOnly](Search.SearchPropositionFlags.FilterOnly.md) | This search proposition will only be displayed when auto-completing a filter in text mode. |
| [IgnoreRecents](Search.SearchPropositionFlags.IgnoreRecents.md) | Recent search queries will not be listed as search propositions. |
| [QueryBuilder](Search.SearchPropositionFlags.QueryBuilder.md) | Indicates that the search propositions are fetched for the query block selector. |
| [NoCategory](Search.SearchPropositionFlags.NoCategory.md) | Indicates that the query builder will not show search propositions categories. |
| [ForceAllProviders](Search.SearchPropositionFlags.ForceAllProviders.md) | The query builder use that flag to show all search providers when the search query is empty. |
