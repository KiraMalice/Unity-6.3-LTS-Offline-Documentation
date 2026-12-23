---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ITableView.AddColumn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ITableView.AddColumn.html"
source_sha256: 696bcc7403f4ce620a45504b6672ec5092e841f6209fe98281719ac31db76f20
---

# [ITableView](Search.ITableView.md).AddColumn

## Declaration

```csharp
public void AddColumn(Vector2 mousePosition,
int activeColumnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mousePosition | Mouse position when adding a new column happened. |
| activeColumnIndex | Column index at which to insert the new column. |

### Description

Invoked when the table view need to add a new column at a specific location.

It is up to the implementation to open a column selector.
