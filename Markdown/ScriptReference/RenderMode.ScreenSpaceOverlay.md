---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderMode.ScreenSpaceOverlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderMode.ScreenSpaceOverlay.html"
source_sha256: 29f02a26c306c7c76a84d1d33a2704b0125866b9e0af6001be800b30e4245aba
---

# [RenderMode](RenderMode.md).ScreenSpaceOverlay

## Declaration

```csharp

```

### Description

Render at the end of the Scene using a 2D Canvas.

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
