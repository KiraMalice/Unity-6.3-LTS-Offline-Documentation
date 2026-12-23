---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.ICapabilities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.ICapabilities.html"
source_sha256: eeb3bc511a1aacabe5b85f7820708ee12561a3df5c81d208ed1c7712e82c6b95
---

# ICapabilities

interface in
UnityEngine.Audio

## Declaration

```csharp

```

### Description

Describes the runtime behaviour of the [GeneratorInstance](Audio.GeneratorInstance.md).
These reported values are cached in the beginning and assumed to not change.

This must be implemented identically on both the asset / component / offline version in [IAudioGenerator](Audio.IAudioGenerator.md)
and the runtime instance [IRealtime](Audio.GeneratorInstance.IRealtime.md).
This is so that offline tooling and asset management can reason about the content in advance,
and the engine identically so without depending on loading each other.

### Properties

| Property | Description |
| --- | --- |
| [isFinite](Audio.GeneratorInstance.ICapabilities-isFinite.md) | Return true if this GeneratorInstance is finite, meaning it has a defined length and will terminate eventually. |
| [isRealtime](Audio.GeneratorInstance.ICapabilities-isRealtime.md) | Declare whether this GeneratorInstance must be treated as a source rendering in real time. Realtime generators must be processed at the same sampling rate and buffer size as the system they run in. |
| [length](Audio.GeneratorInstance.ICapabilities-length.md) | If you know your length in advance, you should set it here. Otherwise it's assumed to end at some point in the future, if isFinite is set to true. |
