---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/terrain-Runtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/terrain-Runtime.html"
source_sha256: 9ea0a58b72d3ea15a13f365e3f1ce2f3dcd468ad3579b0b89468675c653cba81
---

# Using Terrain at runtime

The Terrain system uses dedicated Unity engine resources to function correctly. Unity includes these resources in your application at build time when you have at least one Terrain instance in a scene that’s part of your [build profile](BuildSettings.md).

If your application only creates Terrain instances at runtime, make sure you include at least one Terrain component as a placeholder in a scene listed by your build profile. Unity detects the placeholder and includes the required resources at build time.

> **Tip:** If you’re not using the placeholder in your application, you can hide it. Either [deactivate](DeactivatingGameObjects.md) the GameObject that contains the Terrain component or put this GameObject in a scene that your application doesn’t load.
