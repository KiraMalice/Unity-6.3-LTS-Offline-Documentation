---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter-castShadows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter-castShadows.html"
source_sha256: 55ed9ee03c7a23982edaa4d480ecfa2b69c9f30c6179e24193b5b8d842d5ff87
---

# [SpeedTreeImporter](SpeedTreeImporter.md).castShadows

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp
public bool[] castShadows;
```

### Description

Gets and sets an array of booleans to enable shadow casting for each LOD.

Because shadow casting comes with an increased performance cost, you may want to only render shadows on the SpeedTree assets that are nearest to the player. You can use this feature to improve performance by disabling shadow casting on some of your less detailed LOD levels where the models are far enough away from the camera that the absence of this effect is not noticeable. The array length that you supply must match the number of LOD levels in your SpeedTree asset, and typically would have true values at the start, and false values at the end. For example, if your SpeedTree asset has three LOD levels, you might pass an array of `[ true, true, false ]` to enable shadow casting on the first two LOD levels, but disable it on the third.
