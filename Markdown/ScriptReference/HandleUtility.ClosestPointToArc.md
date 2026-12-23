---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.ClosestPointToArc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.ClosestPointToArc.html"
source_sha256: 5b866a3d0bd69384919e2c44c3f8322fa596c90a52d8ce2de6cdd87f46d75f31
---

# [HandleUtility](HandleUtility.md).ClosestPointToArc

## Declaration

```csharp
public static Vector3 ClosestPointToArc(Vector3 center,
Vector3 normal,
Vector3 from,
float angle,
float radius);
```

### Description

Get the point on an arc (in 3D space) which is closest to the current mouse position.

This function takes the arc defined by its parameters and "flattens" it into screen space. The closest point between the flattened arc and the current mouse position (also in screen space) is then found and converted back into a 3D point on the original 3D arc. This is useful for Handle GUIs that involve rotation of an object around the center of the arc; the 2D mouse movements are converted into 3D space in the familiar way used by Unity's built-in tools.
