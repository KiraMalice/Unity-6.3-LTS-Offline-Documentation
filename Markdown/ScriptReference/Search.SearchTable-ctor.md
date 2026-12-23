---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchTable-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchTable-ctor.html"
source_sha256: 5ca62c4b7caa5e24ac4fcf2d99c835173508d749c6f10e0c2e49328435748f41
---

# SearchTable Constructor

## Declaration

```csharp
public SearchTable(string id,
string name,
IEnumerable<SearchColumn> columnModels);
```

## Declaration

```csharp
public SearchTable(string name,
IEnumerable<SearchColumn> columnModels);
```

## Declaration

```csharp
public SearchTable(Search.SearchTable other,
string newName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Unique id, usually a GUID. |
| name | Name of the table. |
| columnModels | Set of initial columns. |
| other | Table setup to copy columns from. |
| newName | New name of the table if copied from an initial table configuration. |

### Description

Creates a new search table configuration.
