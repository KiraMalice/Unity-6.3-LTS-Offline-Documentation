---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PIX.EndGPUCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PIX.EndGPUCapture.html"
source_sha256: 78b4f939c6693188db6998b150bf4756a94a1a24260b9195e3f6d51ea98f8c31
---

# [PIX](Rendering.PIX.md).EndGPUCapture

## Declaration

```csharp
public static void EndGPUCapture();
```

### Description

Ends the current GPU frame capture in PIX. If not running via PIX, or as a development build, then it has no effect.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class PixControl : MonoBehaviour
{
    public int frameCaptureCount = 1;

    int frameCount = 0;
    bool capturing = false;

    void Awake()
    {
        if (PIX.IsAttached())
        {
            PIX.BeginGPUCapture();
            capturing = true;
        }
    }

    void Update()
    {
        if (frameCount > frameCaptureCount && capturing)
        {
            PIX.EndGPUCapture();
            capturing = false;
        }

        frameCount++;
    }
}
```
