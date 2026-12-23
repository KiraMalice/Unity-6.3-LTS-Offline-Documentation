---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContextAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContextAttribute.html"
source_sha256: c0069b6ae333351d9b14730dae6cd5f56bcfc02b62ca0da0998b63a413a3075e
---

# SearchContextAttribute

class in
UnityEngine.Search

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This attribute can be attached to a component object field in order to have the ObjectField use the advanced Object Picker.

```csharp
[SearchContext("t:mesh is:nested mesh", "asset")]
public UnityEngine.Object assetMesh;
```

### Properties

| Property | Description |
| --- | --- |
| [flags](Search.SearchContextAttribute-flags.md) | Search view flags used to open the Object Picker in various states. |
| [instantiableProviders](Search.SearchContextAttribute-instantiableProviders.md) | Search provider concrete types that will be instantiated and assigned to the Object Picker search context. |
| [providerIds](Search.SearchContextAttribute-providerIds.md) | A list of Search Provider IDs that will be used to create the search context. |
| [query](Search.SearchContextAttribute-query.md) | Initial search query used to open the Object Picker window. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchContextAttribute](Search.SearchContextAttribute-ctor.md) | Search context constructor used to add some search context to an object field. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
