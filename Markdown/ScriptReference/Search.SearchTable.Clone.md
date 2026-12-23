---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchTable.Clone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchTable.Clone.html"
source_sha256: 481795baef7ca891cd656ec4f79ecd33d95884a0accc2ee7b8ab39e12ce7a7fa
---

# [SearchTable](Search.SearchTable.md).Clone

## Declaration

```csharp
public Search.SearchTable Clone(string newName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newName | Name of the new table configuration. |

### Returns

**SearchTable**
The newly created search table, ready to be saved.

### Description

Creates a copy of the search table configuration.

New copies of the search columns will also be created.
