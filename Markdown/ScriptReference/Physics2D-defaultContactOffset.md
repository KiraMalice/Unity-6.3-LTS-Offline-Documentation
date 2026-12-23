---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-defaultContactOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-defaultContactOffset.html"
source_sha256: 8fb1b540085562f8457c3f12a211993a58628d9a85256184e0e4e751146e345a
---

# [Physics2D](Physics2D.md).defaultContactOffset

## Declaration

```csharp
public static float defaultContactOffset;
```

### Description

The default contact offset of the newly created Colliders.

Colliders whose distance is less than the sum of their contactOffset values will generate contacts. The contact offset must be positive. Contact offset allows the collision detection system to predictively enforce the contact constraint even when the objects are slightly separated.
