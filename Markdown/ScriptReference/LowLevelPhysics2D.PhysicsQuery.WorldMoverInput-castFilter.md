---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-castFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-castFilter.html"
source_sha256: c719e1e7aa43f5d738eee07dcbcf16d8b245191e427532b741f194e37af2d6c4
---

# [PhysicsQuery.WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.md).castFilter

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.QueryFilter castFilter;
```

### Description

The filter to use for checking casts.
The advantage of a separate filter to [PhysicsQuery.WorldMoverInput.overlapFilter](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-overlapFilter.md) is that you can check for overlaps in a different way to what you can hit when moving.
For instance, you may or may not want to check for other movers in they existing in the world when moving but you want to always check them for overlap initially.
