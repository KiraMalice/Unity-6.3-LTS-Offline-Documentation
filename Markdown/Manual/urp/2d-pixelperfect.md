---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/2d-pixelperfect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/2d-pixelperfect.html"
source_sha256: df1bf6c73ee78c56321d4984b3a2d4d5e1ad818005604f063534e4ab44933377
---

# Scale and rotate pixel art precisely in URP

To prevent pixel art looking blurry, or distorting when sprites move and rotate, add a pixel perfect camera to your scene in the Universal Render Pipeline (URP).

**Important**: The pixel perfect camera is included by default when you [set up a project for 2D games with the Universal 2D template](../setup-project-2d-game.md). Don’t install the separate [2D Pixel Perfect package](https://docs.unity3d.com/Packages/com.unity.2d.pixel-perfect@latest), which works only with the Built-In Render Pipeline.

| **Topic** | **Description** |
| --- | --- |
| [Add a pixel perfect camera](2d-pixelperfect-prep-sprites.md) | Prepare your sprites, set snap settings, and add the Pixel Perfect Camera component to your main camera. |
| [Configure a pixel perfect camera](2d-pixelperfect-configure.md) | Adjust the viewport in the **Game** view after you add a pixel perfect camera to your scene. |
| [Pixel Perfect Camera component reference](2d-pixelperfect-ref.md) | Explore the properties you can use to automatically adjust the camera to scale and rotate pixel art precisely. |

## Additional resources

- [Work with sprites](../sprite/sprite-landing.md)
- [Cinemachine package](https://docs.unity3d.com/Packages/com.unity.cinemachine@latest)
