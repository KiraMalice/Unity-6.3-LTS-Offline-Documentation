---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryError-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryError-ctor.html"
source_sha256: 5330558cdff40f508979fb2502d652a3e335fed8add23a9119ad730ce511b6c6
---

# QueryError Constructor

## Declaration

```csharp
public QueryError();
```

## Declaration

```csharp
public QueryError(int index,
string reason);
```

## Declaration

```csharp
public QueryError(int index,
int length,
string reason);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index where the error happened. |
| reason | Reason why the parsing failed. |
| length | Length of the block that was being parsed. |

### Description

Construct a new QueryError.
