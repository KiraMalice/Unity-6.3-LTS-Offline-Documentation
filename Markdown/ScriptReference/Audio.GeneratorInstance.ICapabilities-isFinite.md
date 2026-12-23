---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.ICapabilities-isFinite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.ICapabilities-isFinite.html"
source_sha256: 2dfedc003c814165145c4e1a35061c5d9c2e4ece47b5104f762bd6a491c44a74
---

# [GeneratorInstance.ICapabilities](Audio.GeneratorInstance.ICapabilities.md).isFinite

## Declaration

```csharp
public bool isFinite;
```

### Description

Return true if this [GeneratorInstance](Audio.GeneratorInstance.md) is finite, meaning it has a defined length and will terminate eventually.

[GeneratorInstance](Audio.GeneratorInstance.md) do not have to know their length ahead of time but for static content and editor tooling it helps.
  
  
Additional resources: length
