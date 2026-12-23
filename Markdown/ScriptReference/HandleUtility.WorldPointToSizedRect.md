---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.WorldPointToSizedRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.WorldPointToSizedRect.html"
source_sha256: 7da878c25f434b6d0ccb0b7bd3fdea6f740dbe3d7eb430594e9c199eac38b03a
---

# [HandleUtility](HandleUtility.md).WorldPointToSizedRect

## Declaration

```csharp
public static Rect WorldPointToSizedRect(Vector3 position,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The world-space position to use. |
| content | The content to make room for. |
| style | The style to use. The style's alignment. |

### Description

Calculate a rectangle to display a 2D GUI element near a projected point in 3D space.

This function is useful when 3D objects need labels or other 2D controls that follow them around in 3D space as the camera moves.
