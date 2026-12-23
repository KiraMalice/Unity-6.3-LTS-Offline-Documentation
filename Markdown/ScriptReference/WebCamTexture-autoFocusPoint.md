---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-autoFocusPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-autoFocusPoint.html"
source_sha256: ec8510efb4d5a74a61b110411a92eb8a905461b67fa441b0f2277f5177125ce9
---

# [WebCamTexture](WebCamTexture.md).autoFocusPoint

## Declaration

```csharp
public Nullable<Vector2> autoFocusPoint;
```

### Description

This property allows you to set/get the auto focus point of the camera. This works only on **Android** and **iOS** devices.

[Vector2.x](Vector2-x.md) and [Vector2.y](Vector2-y.md) components are relative values in the range 0..1 with the origin (0, 0) positioned at the bottom left corner of the texture.
This property can be set when the current texture is playing (after [WebCamTexture.Play](WebCamTexture.Play.md) method has been called). After a new value has been set, the device camera automatically refocuses using the new auto focus point.
After refocusing, the camera focus is then locked. In order to disable use of the focus point and switch back to continuous auto-focus mode, the autoFocusPoint property should
be set to **null**. If this feature is not supported by the camera device or if it is currently not possible to focus (for example because the previous focus attempt has not yet finished)
then the previous value for the focus point setting is not changed. Setting this property to a value where either x or y is outside of the range 0..1 causes the focus point to be reset to null
and the camera to be switched back to continuous auto-focus mode.  
  
**Note:** this feature may not be supported by front-facing camera devices.  
  
Additional resources: [WebCamDevice.isAutoFocusPointSupported](WebCamDevice-isAutoFocusPointSupported.md).
