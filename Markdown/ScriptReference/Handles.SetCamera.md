---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.SetCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.SetCamera.html"
source_sha256: 1aee53a1ffbf9d6cf312f2eb8af835c418e516604281c89a1639ef87896a5c16
---

# [Handles](Handles.md).SetCamera

## Declaration

```csharp
public static void SetCamera(Camera camera);
```

## Declaration

```csharp
public static void SetCamera(Rect position,
Camera camera);
```

### Description

Set the current camera so all Handles and Gizmos are draw with its settings.

Sets [Camera.current](Camera-current.md) to be `camera` and sets its pixelRect.. This does not draw the camera, only sets it to be "active". To draw it use [DrawCamera](Handles.DrawCamera.md).
