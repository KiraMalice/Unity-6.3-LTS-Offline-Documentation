---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchSelectorAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchSelectorAttribute.html"
source_sha256: 3bdbb6dfe11efdc2ecb210388cfe3cc510abe715e2f8fd03f4ea06e0211eb5c7
---

# SearchSelectorAttribute

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Search selector attribute used to define how a custom value can be selected from a search item.

Here's an example to select the number of line of code of text assets.
> select{p: \*.cs, @path, @loc}.

```csharp
[SearchSelector("loc", provider: "asset")]
static object SelectLineOfCode(SearchSelectorArgs args)
{
    TextAsset textAsset = args.current.ToObject<TextAsset>();
    if (textAsset)
        return textAsset.text.Split('\n').Length;

    return null;
}
```

### Properties

| Property | Description |
| --- | --- |
| [cacheable](Search.SearchSelectorAttribute-cacheable.md) | Set the cacheable property if you do not want the search backend to pull cached values from the property database. |
