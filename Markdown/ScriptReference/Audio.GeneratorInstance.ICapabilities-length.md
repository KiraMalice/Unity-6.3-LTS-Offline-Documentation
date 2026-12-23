---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.ICapabilities-length.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.ICapabilities-length.html"
source_sha256: 8b3368aa492f4f2e4fa3223b4dd8ef38816dc74855a71f25eaeb3a278b2b7ed9
---

# [GeneratorInstance.ICapabilities](Audio.GeneratorInstance.ICapabilities.md).length

## Declaration

```csharp
public Nullable<DiscreteTime> length;
```

### Description

If you know your length in advance, you should set it here. Otherwise it's assumed to end at some point in the future,
if isFinite is set to true.

This value is ignored for [GeneratorInstance](Audio.GeneratorInstance.md)s that are not finite (ie. isFinite).
