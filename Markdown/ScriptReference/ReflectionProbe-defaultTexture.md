---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-defaultTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-defaultTexture.html"
source_sha256: 82f64c33bf71288cf29819de9b645604a78d4c19502e3b6cd3316620278e2b9d
---

# [ReflectionProbe](ReflectionProbe.md).defaultTexture

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public static Texture defaultTexture;
```

### Description

The surface texture of the default reflection probe that captures the environment contribution. Read only.

Unity maps this texture onto the surface of the default reflection probe.  
  
When you generate lighting for a scene, Unity bakes a default Reflection Probe to capture environment lighting.  
  
Additional resources: [ReflectionProbe.texture](ReflectionProbe-texture.md).
