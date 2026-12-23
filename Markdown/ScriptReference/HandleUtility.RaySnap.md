---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.RaySnap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.RaySnap.html"
source_sha256: 9152926a228659b179903194ce0dbe996054c3eee6d385ff6f7689acd5794029
---

# [HandleUtility](HandleUtility.md).RaySnap

## Declaration

```csharp
public static object RaySnap(Ray ray);
```

### Returns

**object**
A boxed RaycastHit, null if nothing hit it.

### Description

Casts `ray` against the Scene and reports whether an object lies in its path.

The `ray` only returns intersections with GameObjects that have a collider component attached to them.
