---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.ClosestPointToPolyLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.ClosestPointToPolyLine.html"
source_sha256: 073322bcd6f6303615663c3fa78ac455c6f9483b93a7fb3e43adc25b783d08b7
---

# [HandleUtility](HandleUtility.md).ClosestPointToPolyLine

## Declaration

```csharp
public static Vector3 ClosestPointToPolyLine(params Vector3[] vertices);
```

### Description

Get the point on a polyline (in 3D space) which is closest to the current mouse position.

A polyline is simply a zigzag line defined by a set of points connected in sequence. The ClosestPointToPolyLine function takes the polyline defined by a point array and "flattens" it into screen space. The closest point between the flattened line and the current mouse position (also in screen space) is then found and converted back into a 3D point on the original 3D polyline. This is useful for Handle GUIs that involve manipulating an arbitrary 3D shape using the mouse; the 2D mouse movements are converted into 3D space in the familiar way used by Unity's built-in tools. An example of where this might be used is a racetrack defined by a set of waypoints - a position along the track line could be selected via the mouse using ClosestPointToPolyLine.
