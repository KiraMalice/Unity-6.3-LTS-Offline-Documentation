---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CapsuleCollider2D-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CapsuleCollider2D-size.html"
source_sha256: 7c4e47c34407fbd430e469e44adaea79ed509a3221e3d167e889269db4fb622a
---

# [CapsuleCollider2D](CapsuleCollider2D.md).size

## Declaration

```csharp
public Vector2 size;
```

### Description

The width and height of the capsule area.

The capsule will alter its geometry to fit into this area as best it can. A capsule will automatically adjust the radius of the capsule ends as well as the capsule sides to fit this area. When the capsule area is a 1:1 ratio, the capsule ends will fit together exactly resulting in a circle only.
