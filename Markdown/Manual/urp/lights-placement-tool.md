---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/lights-placement-tool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/lights-placement-tool.html"
source_sha256: 4bc23385ac7e795ba155f14282b0c830b1cd3f9ed7155bface36aa6905e949b8
---

# View and control a light from its perspective in URP

The Universal Render Pipeline (URP) includes the Light Placement Tool which you can use to view a Scene from a light source’s perspective. You can use this tool to move and modify any type of light source.

This tool does not affect any Cameras in your Scene. The Scene View Camera returns to its original position when you disable the Light Placement Tool.

![Light Placement Tool interface in URP showing a scene from a light sources perspective.](../../../uploads/urp/light-placement-tool/light-placement-tool.jpg)


Light Placement Tool interface in URP showing a scene from a light source’s perspective.

## Use the Light Placement Tool

To use the Light Placement Tool :
1. Select a Light GameObject in the inspector window.
2. In the Scene View Toolbar, select the Light Placement Tool icon. ![Light Placement Tool icon](../../../uploads/urp/light-placement-tool/light-placement-tool-icon.png). The Scene View Camera automatically changes position to look through the selected Light.
4. Use the Camera controls (pan, orbit, zoom) to adjust the Light’s position.
5. Use the Light’s gizmos to adjust its properties.

To exit the Light Placement Tool use one of the following methods:
\* Press “**Escape**”.
\* Select the Light Placement Tool icon.
\* Select another GameObject.

The Scene View Camera automatically returns to its previous position.

## Additional resources

- [Light components](../lighting-light-components.md)
