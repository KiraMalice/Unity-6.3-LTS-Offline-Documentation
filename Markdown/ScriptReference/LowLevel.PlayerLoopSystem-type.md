---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevel.PlayerLoopSystem-type.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevel.PlayerLoopSystem-type.html"
source_sha256: 300c875cca28206b854890b9e45f268a129b680f97a9767238a5072c1881146f
---

# [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md).type

## Declaration

```csharp
public Type type;
```

### Description

A System.Type used to identify a Player loop system and label it in the Profiler.

Use the `type` property to identify and retrieve a particular default [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md) when iterating over the default or current Player loop. Custom Player loop systems must have this property to identify them, but it can be an empty class. Valid struct types for default Player loop systems are available under the `UnityEngine.PlayerLoop` namespace.
