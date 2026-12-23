---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext-builtIn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext-builtIn.html"
source_sha256: 30aaaaa4682186399608f2796e5637860dc3ebfc572a78f70f8367f3d06345af
---

# [ControlContext](Audio.ControlContext.md).builtIn

## Declaration

```csharp
public static Audio.ControlContext builtIn;
```

### Description

The default provided [ControlContext](Audio.ControlContext.md)
which is used and updated in tandem with Unity's built-in audio system.

Referencing this instance guarantees that any changes and communication happen in atomic lockstep
with the built in audio system, for deterministic audio results.
