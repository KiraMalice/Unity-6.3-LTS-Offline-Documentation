---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-rect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-rect.html"
source_sha256: 36ebab36c1c6f4d691b45b5c21169c8877f9a50605af7a2f2d86df3fd603384d
---

# [Camera](Camera.md).rect

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Rect rect;
```

### Description

Where on the screen is the camera rendered in normalized coordinates.

In `rect`, the bottom-left of the screen is (0,0) and the top-right of the screen is (1,1).

```csharp
using UnityEngine;

// Change the width of the viewport each time space key is pressed

public class ExampleClass : MonoBehaviour
{
    private Camera cam;

    void Start()
    {
        cam = Camera.main;
    }

    void Update()
    {
        if (Input.GetKey("space"))
        {
            // choose the margin randomly
            float margin = Random.Range(0.0f, 0.3f);
            // setup the rectangle
            cam.rect = new Rect(margin, 0.0f, 1.0f - margin * 2.0f, 1.0f);
        }
    }
}
```
