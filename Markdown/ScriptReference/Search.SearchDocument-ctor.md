---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchDocument-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchDocument-ctor.html"
source_sha256: 707b32ec3a8259cb08b653950c6d13b7b75bff2db433f928adc350e8fcdbabab
---

# [SearchDocument](Search.SearchDocument.md).SearchDocument Constructor

## Declaration

```csharp
public SearchDocument(Search.SearchDocument doc,
int score);
```

## Declaration

```csharp
public SearchDocument(string id,
string name,
string source,
int score);
```

## Declaration

```csharp
public SearchDocument(Search.SearchDocument doc,
string path);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Document unique ID in the search index. |
| doc | Source document to copy properties from. |
| score | Document score used for sorting. |
| index | Document position in the search index. |
| path | Document path (i.e. asset path or transform path) if any. |
| name | Document name (for example, asset path or transform path) if any. |
| source | Document contained source path or ID. This is usually defined for nested objects with a prefab or a scene. |

### Description

Create a new SearchDocument.
