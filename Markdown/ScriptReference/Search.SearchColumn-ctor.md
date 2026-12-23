---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchColumn-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchColumn-ctor.html"
source_sha256: 2a165571f4799bb450e4563117d1138915b1697fc561240058c85d96c185487a
---

# SearchColumn Constructor

## Declaration

```csharp
public SearchColumn(string path,
GUIContent content,
Search.SearchColumnFlags options);
```

## Declaration

```csharp
public SearchColumn(string path,
string selector,
GUIContent content,
Search.SearchColumnFlags options);
```

## Declaration

```csharp
public SearchColumn(string path,
string selector,
string provider,
GUIContent content,
Search.SearchColumnFlags options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Serialization path of the column. |
| content | Content to render the column header. |
| options | Column flags. |
| selector | Selector used to fetch the field data of a search item. See [SearchSelectorAttribute](Search.SearchSelectorAttribute.md). |
| provider | Column provider used to manage the column. See [SearchColumnProviderAttribute](Search.SearchColumnProviderAttribute.md). |

### Description

Creates a new search column.
