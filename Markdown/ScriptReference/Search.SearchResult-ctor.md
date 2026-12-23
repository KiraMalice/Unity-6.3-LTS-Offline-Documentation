---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchResult-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchResult-ctor.html"
source_sha256: c6233f3b0dc23053b5607ae77a3bcc87b25bd441cab57db783e7891f5da5b877
---

# SearchResult Constructor

## Declaration

```csharp
public SearchResult(string id,
int index,
int score);
```

## Declaration

```csharp
public SearchResult(int index);
```

## Declaration

```csharp
public SearchResult(int index,
int score);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the document containing the result. |
| index | Index of the document containing the result. |
| score | Relevance core of the result. A lower score indicates it is a more relevant result. |

### Description

Creates a new SearchResult.
