---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoRenderMode.CameraNearPlane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoRenderMode.CameraNearPlane.html"
source_sha256: d00a904d16378998a24ec315c29b6234c732feabe2f51f35f1eab14bee8e8144
---

# [VideoRenderMode](Video.VideoRenderMode.md).CameraNearPlane

## Declaration

```csharp

```

### Description

Draw video content in front of a camera's scene.

Scene content is visible through any transparent areas of the video content.  
  
Use for cutscenes, splashscreens and videos that overlay the scene.
Since the VideoPlayer has a transparency control, you can use this render mode to display the video on top of an active scene and still see as much of the scene as you want behind it. To control the transparency, use [VideoPlayer.targetCameraAlpha](Video.VideoPlayer-targetCameraAlpha.md).  
  
The [Camera](Camera.md) clipping planes determine where video content is rendered. Video content is offset by a factor of 0.00005.
To render scene content on top of the video, you have to position it between [Camera.nearClipPlane](Camera-nearClipPlane.md) and [Camera.nearClipPlane](Camera-nearClipPlane.md) + ([Camera.farClipPlane](Camera-farClipPlane.md) - [Camera.nearClipPlane](Camera-nearClipPlane.md)) \* 0.00005.
