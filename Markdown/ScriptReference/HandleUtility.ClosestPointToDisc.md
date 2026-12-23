---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.ClosestPointToDisc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.ClosestPointToDisc.html"
source_sha256: f45f64559272f4c01047da761e678af19fe13e03b4ced1bcfdc8508bedabb7ab
---

# [HandleUtility](HandleUtility.md).ClosestPointToDisc

## Declaration

```csharp
public static Vector3 ClosestPointToDisc(Vector3 center,
Vector3 normal,
float radius);
```

### Description

Get the point on an disc (in 3D space) which is closest to the current mouse position.

This function takes the disc defined by its parameters and "flattens" it into screen space. The closest point between the flattened disc and the current mouse position (also in screen space) is then found and converted back into a 3D point on the original 3D disc. This is useful for Handle GUIs that involve rotation of an object around the center of the disc; the 2D mouse movements are converted into 3D space in the familiar way used by Unity's built-in tools.
