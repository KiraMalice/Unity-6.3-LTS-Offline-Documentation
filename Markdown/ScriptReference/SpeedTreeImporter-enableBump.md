---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter-enableBump.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter-enableBump.html"
source_sha256: 3696ede5cd1a12e4cef3d45466225ea2e2c43a33bbe6e7644e7b61f57d175a39
---

# [SpeedTreeImporter](SpeedTreeImporter.md).enableBump

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp
public bool[] enableBump;
```

### Description

Gets and sets an array of booleans to enable normal mapping for each LOD.

Because normal mapping comes with an increased performance cost, you may want to only render normal maps on the SpeedTree assets that are nearest to the player. You can use this feature to improve performance by disabling normal mapping on some of your less detailed LOD levels where the models are far enough away from the camera that the absence of this effect is not noticeable. The array length that you supply must match the number of LOD levels in your SpeedTree asset, and typically would have true values at the start, and false values at the end. For example, if your SpeedTree asset has three LOD levels, you might pass an array of `[ true, true, false ]` to enable normal mapping on the first two LOD levels, but disable it on the third.
