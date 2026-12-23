---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchColumn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchColumn.html"
source_sha256: bc217b8be25fbe949ca04efe81ccd2f0cb91309be6176474acca60d2b124a70e
---

# SearchColumn

class in
UnityEditor.Search

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

## Declaration

```csharp

```

### Description

Search columns are used to display additional information in the Search Table view.

See [SearchProvider.fetchColumns](Search.SearchProvider-fetchColumns.md) and [SearchColumnProviderAttribute](Search.SearchColumnProviderAttribute.md) for some examples.

### Properties

| Property | Description |
| --- | --- |
| [binder](Search.SearchColumn-binder.md) | If defined, the binder delegate is used to apply contextual data to a visual element. |
| [cellCreator](Search.SearchColumn-cellCreator.md) | If defined, the cell creator delegate is used to customize how the search column displays its information. |
| [comparer](Search.SearchColumn-comparer.md) | If defined, the comparer delegate is used to sort search results based on the value displayed in that column. |
| [content](Search.SearchColumn-content.md) | The content is used to display the search column label and image in its header. |
| [drawer](Search.SearchColumn-drawer.md) | If defined, the drawer delegate is used to customize how the search column displays its information. |
| [getter](Search.SearchColumn-getter.md) | If defined, the getter delegate is used to customize how the search field data is extracted and transformed for display (see SearchColumn.drawer). |
| [name](Search.SearchColumn-name.md) | Name of the search column. |
| [options](Search.SearchColumn-options.md) | Various options used to define how a search column is presented. |
| [path](Search.SearchColumn-path.md) | The path can be used by the column delegates to interpret how the data can be manipulated. |
| [provider](Search.SearchColumn-provider.md) | The provider is used to indicate which search column provider (see SearchColumn) is used to define the search column format. |
| [selector](Search.SearchColumn-selector.md) | The selector is used by the column delegates to fetch the search field data. |
| [setter](Search.SearchColumn-setter.md) | If defined, the setter delegate writes back the value to the corresponding field of the search result. |
| [width](Search.SearchColumn-width.md) | The column width is used to set the Search Table view column width. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchColumn](Search.SearchColumn-ctor.md) | Creates a new search column. |

### Public Methods

| Method | Description |
| --- | --- |
| [InitFunctors](Search.SearchColumn.InitFunctors.md) | Initialize the column provider functors. |

### Static Methods

| Method | Description |
| --- | --- |
| [Enumerate](Search.SearchColumn.Enumerate.md) | Enumerate a set of columns for a variety of search items. |
