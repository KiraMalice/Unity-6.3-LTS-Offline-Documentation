---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContextAttribute-providerIds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContextAttribute-providerIds.html"
source_sha256: 0531d84edfb079de8b8afdc0e479a012a546845e394304ea6d9fa63539616c8e
---

# [SearchContextAttribute](Search.SearchContextAttribute.md).providerIds

## Declaration

```csharp
public string[] providerIds;
```

### Description

A list of Search Provider IDs that will be used to create the search context.

```csharp
const string assetProviders = "adb;asset";

[SearchContext("t:prefab", "expression;asset;scene", SearchViewFlags.GridView)]
public GameObject prefab;
```
