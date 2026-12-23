---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.Manual.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.Manual.Update.html"
source_sha256: 6198b26e3964323fcd96b057a62037ccf13cbcb812fa4cdb4d1714c63979f5eb
---

# [ControlContext.Manual](Audio.ControlContext.Manual.md).Update

## Declaration

```csharp
public void Update();
```

### Description

Update and submit any queued commands found on [ControlContext](Audio.ControlContext.md),
making them available to the mixing functionality functions.

This also performs general maintenance and disposes [ProcessorInstance](Audio.ProcessorInstance.md)s asynchronously.
This must currently not be called while a mix is ongoing (ControlContext.Manual can currently only be used from one thread).
This is called automatically on [ControlContext.builtIn](Audio.ControlContext-builtIn.md) as a part of the normal Unity audio system update.
  
  
Additional resources: [UpdateAudio](PlayerLoop.PostLateUpdate.UpdateAudio.md)
