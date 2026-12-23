---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/Post-Processing-Film-Grain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/Post-Processing-Film-Grain.html"
source_sha256: 3c846809bf4661dd6706500c4a9459d0d214a7e0226af86afc64b3420f9b150e
---

# Film Grain Volume Override reference for URP

![Scene with Film Grain effect turned off.](../../../uploads/urp/post-proc/film-grain-off.png)


Scene with Film Grain effect turned off.


![Scene with Film Grain effect turned on.](../../../uploads/urp/post-proc/film-grain.png)


Scene with Film Grain effect turned on.

The Film Grain effect simulates the random optical texture of photographic film, usually caused by small particles being present on the physical film.

## Properties

| **Property** | **Description** |
| --- | --- |
| **Type** | Use the drop-down to select the type of grain to use. You can select from a list of presets that URP includes, or select **Custom** to provide your own grain Texture. |
| **Texture** | Assign a Texture that this effect uses as a custom grain Texture.This property is only available when **Type** is set to **Custom**. |
| **Intensity** | Use the slider to set the strength of the Film Grain effect. |
| **Response** | Use the slider to set the noisiness response curve. The higher you set this value, the less noise there is in brighter areas. |
