---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditorUtils-virtualCameraPreviewInstantiator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditorUtils-virtualCameraPreviewInstantiator.html"
source_sha256: 83c4a79484044dbc92d3becf0eac3d4030ac1da274185bd5a446d4b3ee5c3236
---

# [CameraEditorUtils](CameraEditorUtils.md).virtualCameraPreviewInstantiator

## Declaration

```csharp
public static Func<Camera> virtualCameraPreviewInstantiator;
```

### Description

Override this function to pass your own Camera provider to generate previews for virtual cameras.

When set, the Cameras Overlay uses the returned Camera to generate previews for virtual cameras, such as the Cinemachine Camera, which are not represented by a Camera instance.
This is useful when a camera GameObject must have additional components.
