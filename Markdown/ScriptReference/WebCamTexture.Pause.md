---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture.Pause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture.Pause.html"
source_sha256: fd76ef5702981de3b5616f98d8de3fd12e4d68dcb3922d438597102545638a58
---

# [WebCamTexture](WebCamTexture.md).Pause

## Declaration

```csharp
public void Pause();
```

### Description

Pauses the camera.

Call [Application.RequestUserAuthorization](Application.RequestUserAuthorization.md) before creating a
WebCamTexture.

```csharp
// Starts a camera and assigns the texture to the current renderer.
// Pauses the camera when the "Pause" button is clicked and released.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public WebCamTexture webcamTexture;

    void Start()
    {
        webcamTexture = new WebCamTexture();
        Renderer renderer = GetComponent<Renderer>();
        renderer.material.mainTexture = webcamTexture;
        webcamTexture.Play();
    }

    void OnGUI()
    {
        if (webcamTexture.isPlaying)
            if (GUILayout.Button("Pause"))
                webcamTexture.Pause();

            else if (GUILayout.Button("Play"))
                webcamTexture.Play();
    }
}
```
