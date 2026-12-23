---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderMode.html"
source_sha256: 93ca0dee6856cfbb7747b06451f3190b5fcee257e020f064efd6014e9a5b3cbb
---

# RenderMode

enumeration

## Declaration

```csharp

```

### Description

RenderMode for the Canvas.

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

### Properties

| Property | Description |
| --- | --- |
| [ScreenSpaceOverlay](RenderMode.ScreenSpaceOverlay.md) | Render at the end of the Scene using a 2D Canvas. |
| [ScreenSpaceCamera](RenderMode.ScreenSpaceCamera.md) | Render using the Camera configured on the Canvas. |
| [WorldSpace](RenderMode.WorldSpace.md) | Render using any Camera in the Scene that can render the layer. |
