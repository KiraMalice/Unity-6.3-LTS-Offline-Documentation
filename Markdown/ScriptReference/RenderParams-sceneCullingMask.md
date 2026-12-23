---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderParams-sceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderParams-sceneCullingMask.html"
source_sha256: ca67f354f21179752bc3387acd33d5ecd297d336861e79b02878a0b0aae16b18
---

# [RenderParams](RenderParams.md).sceneCullingMask

## Declaration

```csharp
public ulong sceneCullingMask;
```

### Description

Overrides the scene culling mask for the rendered object. This can help you control prefab stage visibility or entities sub-scene visibiliy. This property is only available in the Editor, you can still access it in a Player but it'll be ignored..

This property is similar to the [GameObject.sceneCullingMask](GameObject-sceneCullingMask.md) property.
