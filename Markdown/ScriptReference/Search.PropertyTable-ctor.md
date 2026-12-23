---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyTable-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyTable-ctor.html"
source_sha256: d6aab06bcb58d91c945f9536cdf287da8bcc005baf55a5155715f59b424e22ca
---

**Method group is Obsolete**

# PropertyTable Constructor

## Declaration

```csharp
Obsolete 


public PropertyTable(string serializationUID,
Search.ITableView tableView);
```

### Parameters

| Parameter | Description |
| --- | --- |
| serializationUID | Unique ID used to serialize the property table. |
| tableView | Table view host. |

### Description

Creates a search property table.

The table view host is resposible to provide all the data the search property table needs. See [ITableView](Search.ITableView.md).
