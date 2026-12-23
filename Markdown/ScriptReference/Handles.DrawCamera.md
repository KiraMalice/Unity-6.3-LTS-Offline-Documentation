---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawCamera.html"
source_sha256: f51a0790522af89229cc633f9af0cfd0feca8a2eb7a7070364aa53ea163e8314
---

# [Handles](Handles.md).DrawCamera

## Declaration

```csharp
public static void DrawCamera(Rect position,
Camera camera);
```

## Declaration

```csharp
public static void DrawCamera(Rect position,
Camera camera,
DrawCameraMode drawMode = UnityEditor.DrawCameraMode.Normal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The area to draw the camera within in GUI coordinates. |
| camera | The camera to draw. |
| drawMode | How the camera is drawn (textured, wireframe, etc.). |

### Description

Draws a camera inside a rectangle.

This function also sets [Camera.current](Camera-current.md) to `camera`. It sets the camera's pixelRect to `position`, but in screen coordinates. This might be different from GUI coordinates if you are using a high DPI display.  
  
**Note:** Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) where you might want to have constant screen-sized handles.  
  
See Also [EditorGUIUtility.pixelsPerPoint](EditorGUIUtility-pixelsPerPoint.md).
