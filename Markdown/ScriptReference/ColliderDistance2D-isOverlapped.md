---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColliderDistance2D-isOverlapped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColliderDistance2D-isOverlapped.html"
source_sha256: 45c5ae99d3b408eab0acd1607cde3921de683b09712e648e63db9f2b6dd86cd0
---

# [ColliderDistance2D](ColliderDistance2D.md).isOverlapped

## Declaration

```csharp
public bool isOverlapped;
```

### Description

Gets whether the `distance` represents an overlap or not.

The [distance](ColliderDistance2D-distance.md) can be positive indicating that the [Collider2D](Collider2D.md) are separated (not overlapped), zero indicating that they are touching (but not overlapped) or negative indicating that they are overlapped.  
  
This property is therefore a check to see if [distance](ColliderDistance2D-distance.md) is negative which indicates the [Collider2D](Collider2D.md) are overlapped.
