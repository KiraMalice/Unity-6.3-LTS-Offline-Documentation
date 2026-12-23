---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.IRealtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.IRealtime.html"
source_sha256: d44239cba672a5b8fc3774413723db070196f6835980226406101d3dfd525819
---

# IRealtime

interface in
UnityEngine.Audio

## Declaration

```csharp

```

### Description

Base interface for the common processing logic of a [ProcessorInstance](Audio.ProcessorInstance.md).

All [ProcessorInstance](Audio.ProcessorInstance.md)s must implement this interface to be fully formed,
though usually each specific [ProcessorInstance](Audio.ProcessorInstance.md) implements a more specific interface inheriting from this one.
  
  
Additional resources: GeneratorInstance.IRealtime, ProcessorInstance.IControl\_1

### Public Methods

| Method | Description |
| --- | --- |
| [Update](Audio.ProcessorInstance.IRealtime.Update.md) | Implement this function to react to data sent to the ProcessorInstance or communicate something back. |
