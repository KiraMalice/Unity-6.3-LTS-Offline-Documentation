---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchProvider-fetchPropositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchProvider-fetchPropositions.html"
source_sha256: 8c75328587e6daf41b170ece3a38184347b794a2f514274eb68a0b3892068794
---

# [SearchProvider](Search.SearchProvider.md).fetchPropositions

## Declaration

```csharp
public Func<SearchContext,SearchPropositionOptions,IEnumerable<SearchProposition>> fetchPropositions;
```

### Description

Handler used to enumerate search propositions when the user is using TAB to auto-complete a query.

```csharp
IEnumerable<SearchProposition> FetchPropositions(SearchContext context, SearchPropositionOptions options)
{
  foreach (var f in myFilters)
    yield return new SearchProposition(f.name, f.name, f.label);
}
```
