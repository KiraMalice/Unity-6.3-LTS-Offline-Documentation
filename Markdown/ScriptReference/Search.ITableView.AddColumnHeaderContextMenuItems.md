---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ITableView.AddColumnHeaderContextMenuItems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ITableView.AddColumnHeaderContextMenuItems.html"
source_sha256: 17b6233d1bf2fcf016dc37efe91b8150080d24149e37d21b2fe0a3eed10cb312
---

**Method group is Obsolete**

# [ITableView](Search.ITableView.md).AddColumnHeaderContextMenuItems

## Declaration

```csharp
Obsolete 


public bool AddColumnHeaderContextMenuItems(GenericMenu menu);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | Menu in which to add new menu items. |

### Returns

**bool**
Return true if any menu items was added.

### Description

Invoked when the user opens a contextual menu on a column.

---

## Declaration

```csharp
Obsolete 


public void AddColumnHeaderContextMenuItems(GenericMenu menu,
Search.SearchColumn sourceColumn);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menu | Menu in which to add new menu items. |
| sourceColumn | Selected column. |

### Description

Invoked when the user opens a contextual menu on a column.
