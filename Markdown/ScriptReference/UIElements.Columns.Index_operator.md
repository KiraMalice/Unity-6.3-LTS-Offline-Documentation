---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Columns.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Columns.Index_operator.html"
source_sha256: 36d00611a640b75415c2d4db89ef6ac96b847f3ab8a7c3fb2bd6fe6f7dc8ae67
---

# [Columns](UIElements.Columns.md).this[int]

## Declaration

```csharp
public UIElements.Column this[int];
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the colum to locate. |

### Returns

**Column**
The column at the specified index.

### Description

Returns the column at the specified index.

---

## Declaration

```csharp
public UIElements.Column this[string];
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the column to locate. |

### Returns

**Column**
The column with the specified name.

### Description

Returns the column with the specified name.

Name must be unique in a column collection. Only the first with matching name will be returned.
