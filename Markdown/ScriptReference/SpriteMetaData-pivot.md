---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteMetaData-pivot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteMetaData-pivot.html"
source_sha256: 56c16d00979e6b9e87919dc856d7c77320ad45b85ba587871b3cfd9069261881
---

# [SpriteMetaData](SpriteMetaData.md).pivot

## Declaration

```csharp
public Vector2 pivot;
```

### Description

The pivot point of the Sprite, relative to its bounding rectangle.

The pivot point is usually specified in (x, y) values within a range of (0-1). For example: The upper left of the rectangle is (0,0); the bottom right of the rectangle is (1,1), and the center of the rectangle is (0.5,0.5).  
  
The pivot point can also be placed outside the bounding rectangle. Do this by using values outside the (0-1) range. For example: A position central but far above the bounding rectangle is (0.5,-2). A position in line with the bottom of the bounding rectangle and to the far right outside the bounding rectangle is (3,1).
