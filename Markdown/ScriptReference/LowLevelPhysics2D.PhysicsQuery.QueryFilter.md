---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.QueryFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.QueryFilter.html"
source_sha256: 82a183eff8c6e6ed4f362f59031ef114e077e663e850209f1acc4f98d351d3bd
---

# QueryFilter

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A query filter is used to filter query results known as "hits".
For example, you may want a ray-cast representing a projectile to hit players and the static environment but not debris.

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultCategories](LowLevelPhysics2D.PhysicsQuery.QueryFilter.DefaultCategories.md) | The default categories used. |
| [defaultFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter-defaultFilter.md) | Get the default query filter that hits everything. This uses both QueryFilter.DefaultCategories and QueryFilter.DefaultHitCategories. |
| [DefaultHitCategories](LowLevelPhysics2D.PhysicsQuery.QueryFilter.DefaultHitCategories.md) | The default hit categories used. |
| [Everything](LowLevelPhysics2D.PhysicsQuery.QueryFilter.Everything.md) | Get a query filter that is all categories and hit everything. |

### Properties

| Property | Description |
| --- | --- |
| [categories](LowLevelPhysics2D.PhysicsQuery.QueryFilter-categories.md) | The categories this query is using. Usually you would only set one bit but multiple are allowed. |
| [hitCategories](LowLevelPhysics2D.PhysicsQuery.QueryFilter-hitCategories.md) | The categories this query will produce hits with. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsQuery.QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter-ctor.md) | Create a default filter set as QueryFilter.defaultFilter. |
