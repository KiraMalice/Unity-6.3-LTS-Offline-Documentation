---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-requestedFPS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-requestedFPS.html"
source_sha256: 011e1f2c2f9ad166d69aea9ea96baa04dae9b3007d7880e52f99d9033cfbfd86
---

# [WebCamTexture](WebCamTexture.md).requestedFPS

## Declaration

```csharp
public float requestedFPS;
```

### Description

Set the requested frame rate of the camera device (in frames per second).

It will use a closest frame rate to the one requested which is supported by the camera.
The requested values only have an effect when set while the camera is not running.
