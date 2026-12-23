---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.QueryFilter-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.QueryFilter-ctor.html"
source_sha256: dce773e4a039fed198b02ecf28003d9f27ba7dfc2de890b44b06d284104f4e97
---

# PhysicsQuery.QueryFilter Constructor

## Declaration

```csharp
public PhysicsQuery.QueryFilter();
```

### Description

Create a default filter set as QueryFilter.defaultFilter.

---

## Declaration

```csharp
public PhysicsQuery.QueryFilter(LowLevelPhysics2D.PhysicsMask categories,
LowLevelPhysics2D.PhysicsMask hitCategories);
```

### Parameters

| Parameter | Description |
| --- | --- |
| categories | A [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md) defining the categories this query is using. |
| hitCategories | A [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md) defining the categories this query will produce hits with. |

### Description

Create a query filter.
