---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ObjectIdRequest-destination.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ObjectIdRequest-destination.html"
source_sha256: 18e8ea1c7ebf1377e412d054ad9deccd1fb68967e72af073caa29d7c588f9fba
---

# [ObjectIdRequest](Rendering.ObjectIdRequest.md).destination

## Declaration

```csharp
public RenderTexture destination;
```

### Description

RenderTexture to store the rendering result of the request. The colors in this RenderTexture can be decoded to determine the object that was rendered at each pixel, first by decoding the color to an index using [ObjectIdResult.DecodeIdFromColor](Rendering.ObjectIdResult.DecodeIdFromColor.md) and then by looking this index up in ObjectIdResult.\_idToObjectMapping.
