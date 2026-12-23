---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderMode.WorldSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderMode.WorldSpace.html"
source_sha256: b385d3c998d073171117a7e6c0bd79f3dae423616c5f55084a48563edaf54e32
---

# [RenderMode](RenderMode.md).WorldSpace

## Declaration

```csharp

```

### Description

Render using any [Camera](Camera.md) in the Scene that can render the layer.

```csharp
//Attach this script to your Canvas GameObject

using UnityEngine;

public class Example : MonoBehaviour
{
    enum RenderModeStates { camera, overlay, world };
    RenderModeStates m_RenderModeStates;

    Canvas m_Canvas;

    // Use this for initialization
    void Start()
    {
        m_Canvas = GetComponent<Canvas>();
    }

    // Update is called once per frame
    void Update()
    {
        //Press the space key to switch between render mode states
        if (Input.GetKeyDown(KeyCode.Space))
        {
            ChangeState();
        }
    }

    void ChangeState()
    {
        switch (m_RenderModeStates)
        {
            case RenderModeStates.camera:
                m_Canvas.renderMode = RenderMode.ScreenSpaceCamera;
                m_RenderModeStates = RenderModeStates.overlay;
                break;

            case RenderModeStates.overlay:
                m_Canvas.renderMode = RenderMode.ScreenSpaceOverlay;
                m_RenderModeStates = RenderModeStates.world;
                break;
            case RenderModeStates.world:
                m_Canvas.renderMode = RenderMode.WorldSpace;
                m_RenderModeStates = RenderModeStates.camera;

                break;
        }
    }
}
```
