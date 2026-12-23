---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-receiveShadows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-receiveShadows.html"
source_sha256: f1c39ec2526f7ddd0280a9a4d8cbdd06ec0947265ebfb3903e2c8fcc541f6ab8
---

# [Renderer](Renderer.md).receiveShadows

## Declaration

```csharp
public bool receiveShadows;
```

### Description

Does this object receive shadows?

Usually objects should receive shadows, but turning this off can be useful for optimization purposes, in cases of when you know that no shadows will be needed on this particular object.  
  
Note that receive shadows flag is not used when using one of Deferred rendering paths; all objects receive shadows there.  
  
Additional resources: [shadowCastingMode](Renderer-shadowCastingMode.md).
