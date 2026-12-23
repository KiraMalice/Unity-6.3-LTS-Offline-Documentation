---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GUIPointToWorldRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GUIPointToWorldRay.html"
source_sha256: 78bdd9daaa3fb1972a469657ee3a68f3c452219c5b0798193ae95147be017d80
---

# [HandleUtility](HandleUtility.md).GUIPointToWorldRay

## Declaration

```csharp
public static Ray GUIPointToWorldRay(Vector2 position);
```

### Description

Convert 2D GUI position to a world space ray.

Uses the current camera to calculate the ray.  
  
Additional resources: [WorldToGUIPoint](HandleUtility.WorldToGUIPoint.md), [RaySnap](HandleUtility.RaySnap.md).
