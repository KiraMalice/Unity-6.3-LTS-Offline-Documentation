---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ExposedPropertyResolver.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ExposedPropertyResolver.html"
source_sha256: 8b7c69f2b910eb47c485dd5d25bad3222ba5158a6290e448cf580191cfec8549
---

# ExposedPropertyResolver

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Object that is used to resolve references to an ExposedReference field.

This object is used by ExposedReference fields to resolve their values at runtime.  
  
See also:  
• [FrameData](Playables.FrameData.md) – You can find the ExposedPropertyResolver as a member of the FrameData structure you receive in Playable.PrepareFrame  
• ExposedReference – You pass the ExposedPropertyResolver to the Resolve method to get the value at runtime.
