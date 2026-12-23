---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchPropositionFlags.QueryBuilder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchPropositionFlags.QueryBuilder.html"
source_sha256: 30d30118a54b5676762ada522d12e5e3c816ea68b785eefdb599a1c4a5b58e3c
---

# [SearchPropositionFlags](Search.SearchPropositionFlags.md).QueryBuilder

## Declaration

```csharp

```

### Description

Indicates that the search propositions are fetched for the query block selector.

```csharp
static IEnumerable<SearchProposition> EnumerateDecalPropositions(SearchContext context, SearchPropositionOptions options)
{
    if (!options.flags.HasAny(SearchPropositionFlags.QueryBuilder))
        yield break;

    var shaderIcon = EditorGUIUtility.Load("Shader Icon") as Texture2D;
    yield return new SearchProposition(category: "Affects", label: "Base Color", replacement: "affectalbedo=1", icon: shaderIcon);
    yield return new SearchProposition(category: "Affects", label: "Normal", replacement: "affectnormal=1", icon: shaderIcon);
    yield return new SearchProposition(category: "Affects", label: "Metal", replacement: "affectmetal=1", icon: shaderIcon);
    yield return new SearchProposition(category: "Affects", label: "Ambient Occlusion", replacement: "affectao=1", icon: shaderIcon);
    yield return new SearchProposition(category: "Affects", label: "Smoothness", replacement: "affectsmoothness=1", icon: shaderIcon);
    yield return new SearchProposition(category: "Affects", label: "Emission", replacement: "affectemission=1", icon: shaderIcon);
}
```
