---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchProposition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchProposition.html"
source_sha256: 7857cc30b4ad71f96a66e639037e997d6f556cd3617c9f04de43309d4e17e396
---

# SearchProposition

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Search propositions are used to display choices to the user to add new filters to a search query.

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

### Properties

| Property | Description |
| --- | --- |
| [data](Search.SearchProposition-data.md) | The data field can hold any user data that the user can retrieve later to determine the nature of the proposition. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchProposition](Search.SearchProposition-ctor.md) | Create a new search proposition. |
