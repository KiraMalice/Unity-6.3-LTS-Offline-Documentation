---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.Update.html"
source_sha256: 094783565ff423088c56a7a61eeb6eafb41d1a50d902ef01e4faa103f3c9bdcc
---

# [ControlContext](Audio.ControlContext.md).Update

## Declaration

```csharp
public void Update(Audio.GeneratorInstance generatorInstance);
```

### Description

Manually update this [GeneratorInstance](Audio.GeneratorInstance.md).

This is only valid on nested [ProcessorInstance](Audio.ProcessorInstance.md)s.
You must always update any nested [ProcessorInstance](Audio.ProcessorInstance.md)s you have created.
  
  
Additional resources: [ControlContext.AllocateGenerator](Audio.ControlContext.AllocateGenerator.md), [ControlContext.Configure](Audio.ControlContext.Configure.md)
