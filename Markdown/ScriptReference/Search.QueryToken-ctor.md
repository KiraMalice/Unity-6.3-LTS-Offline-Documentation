---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryToken-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryToken-ctor.html"
source_sha256: 441963483b2a63bfe3c92d576ac7aa2114df9be0b800eb6144b6d2b7745c6ba0
---

# QueryToken Constructor

## Declaration

```csharp
public QueryToken(string text,
int position);
```

## Declaration

```csharp
public QueryToken(string text,
int position,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The value of the token. |
| position | The position of the token in the entire query string. |
| length | The length of the token. |

### Description

Creates a token from a string and a position.
