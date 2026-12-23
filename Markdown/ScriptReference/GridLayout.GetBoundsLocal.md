---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.GetBoundsLocal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.GetBoundsLocal.html"
source_sha256: d2b07442b15e66a6d2accd8699f60e4978f6fc77f92fee044d5a800c4028378f
---

# [GridLayout](GridLayout.md).GetBoundsLocal

## Declaration

```csharp
public Bounds GetBoundsLocal(Vector3Int cellPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cellPosition | Location of the cell. |

### Returns

**Bounds**
Local bounds of cell at the location.

### Description

Returns the local bounds for a cell at the location.

---

## Declaration

```csharp
public Bounds GetBoundsLocal(Vector3 origin,
Vector3 size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | Origin of the group of cells. |
| size | Size of the group of cells. |

### Returns

**Bounds**
Local bounds of the group of cells at the location.

### Description

Returns the local bounds for the groups of cells at the location.
