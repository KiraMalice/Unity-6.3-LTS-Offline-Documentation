---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-videoRotationAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-videoRotationAngle.html"
source_sha256: 20f1a15d763e6a8bc5ee128d728ce0b6427ab61f10edb14eb438cfb37c8a3ff4
---

# [WebCamTexture](WebCamTexture.md).videoRotationAngle

## Declaration

```csharp
public int videoRotationAngle;
```

### Description

Returns an clockwise angle (in degrees), which can be used to rotate a polygon so camera contents are shown in correct orientation.

Call [Application.RequestUserAuthorization](Application.RequestUserAuthorization.md) before creating a
WebCamTexture.

```csharp
// Starts a camera and assigns the texture to the current renderer.
// Updates polygon's orientation according to camera's given angle.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public WebCamTexture webcamTexture;
    public Quaternion baseRotation;
    void Start()
    {
        webcamTexture = new WebCamTexture();
        Renderer renderer = GetComponent<Renderer>();
        renderer.material.mainTexture = webcamTexture;
        baseRotation = transform.rotation;
        webcamTexture.Play();
    }

    void Update()
    {
        transform.rotation = baseRotation * Quaternion.AngleAxis(webcamTexture.videoRotationAngle, Vector3.up);
    }
}
```
