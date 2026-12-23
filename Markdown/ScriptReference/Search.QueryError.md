---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryError.html"
source_sha256: 48fdde7e8ca550cbf6be32a5957842b6756f0029115ca29fd039ae9e06d1e5b1
---

# QueryError

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

A QueryError holds the definition of a query parsing error.

QueryErrors are obtained when parsing a query through the function [QueryEngine.Parse](Search.QueryEngine_1.Parse.md). See [QueryEngine](Search.QueryEngine_1.md) for an example where we recover parsing errors when a query is invalid.

### Properties

| Property | Description |
| --- | --- |
| [index](Search.QueryError-index.md) | Index where the error happened. |
| [length](Search.QueryError-length.md) | Length of the block that was being parsed. |
| [reason](Search.QueryError-reason.md) | Reason why the parsing failed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [QueryError](Search.QueryError-ctor.md) | Construct a new QueryError. |
