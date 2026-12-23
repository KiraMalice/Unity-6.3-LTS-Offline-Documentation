---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchySearchFilter.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchySearchFilter.ToString.html"
source_sha256: 445966caccf9c853cd352da0f41826bbde0a242fabaaff872263fcceae31f42b
---

# [HierarchySearchFilter](Unity.Hierarchy.HierarchySearchFilter.md).ToString

## Declaration

```csharp
public static string ToString(Unity.Hierarchy.HierarchySearchFilterOperator op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | The filter operator |

### Returns

**string**
The operator textual value.

### Description

Converts an operator to its textual value.

---

## Declaration

```csharp
public string ToString();
```

### Description

Converts a filter to its full textual value: <FilerName> <Filter operator> <FilterValue>. The textual value is escaped with double quotation marks if it is necessary.
