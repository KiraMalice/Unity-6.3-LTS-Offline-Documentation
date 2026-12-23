---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.Configuration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.Configuration.html"
source_sha256: 3a69247e343776b59d2be985d4ef2df6f1b8ff31a7499baee863b7d0eedd56a3
---

# Configuration

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

The configuration of a specific instance of a [GeneratorInstance](Audio.GeneratorInstance.md).

This is mainly self-reported from [ICapabilities](Audio.GeneratorInstance.ICapabilities.md) and the GeneratorInstance.IControl\_1.Configure method.

### Properties

| Property | Description |
| --- | --- |
| [isFinite](Audio.GeneratorInstance.Configuration-isFinite.md) | Declares whether this GeneratorInstance instance has a defined length and will eventually end. |
| [isRealtime](Audio.GeneratorInstance.Configuration-isRealtime.md) | Whether this GeneratorInstance instance must be treated as a source rendering in real time. |
| [length](Audio.GeneratorInstance.Configuration-length.md) | Declares the length in seconds of this GeneratorInstance instance, if known. |
| [properties](Audio.GeneratorInstance.Configuration-properties.md) | Optional or additional metadata about the GeneratorInstance instance. |
| [setup](Audio.GeneratorInstance.Configuration-setup.md) | Information on the audio setup of a GeneratorInstance instance, required to be provided to the instantiator in a GeneratorInstance.IControl\_1.Configure call. |
