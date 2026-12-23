---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutput.html"
source_sha256: a70d3a371d4f1ef6ff7153409a1153f6c6108b88529f309402064a15ff3c8f87
---

# BatchCullingOutput

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains the output data where OnPerformCulling will write draw commands into.

### Properties

| Property | Description |
| --- | --- |
| [customCullingResult](Rendering.BatchCullingOutput-customCullingResult.md) | Optional pointer to custom culling result data. |
| [drawCommands](Rendering.BatchCullingOutput-drawCommands.md) | A single-element array of BatchCullingOutputDrawCommands that OnPerformCulling can write into without unnecessary copying. |
