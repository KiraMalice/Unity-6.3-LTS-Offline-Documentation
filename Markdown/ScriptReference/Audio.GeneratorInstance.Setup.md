---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.Setup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.Setup.html"
source_sha256: ab11ce0d5cc7f525f7795a4d7f73dcd1b9abc6c8e1e5349e1a3f3a698caaf99f
---

# Setup

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

Information on the audio setup of the [GeneratorInstance](Audio.GeneratorInstance.md) passed back to the
instantiator from GeneratorInstance.IControl\_1.Configure.

Additional resources: [ControlContext.GetConfiguration](Audio.ControlContext.GetConfiguration.md)

### Properties

| Property | Description |
| --- | --- |
| [sampleRate](Audio.GeneratorInstance.Setup-sampleRate.md) | Declare the sample rate the output of this GeneratorInstance will be played at. |
| [speakerMode](Audio.GeneratorInstance.Setup-speakerMode.md) | Declare the AudioSpeakerMode of this GeneratorInstance and by extension the number of channels this GeneratorInstance will use. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GeneratorInstance.Setup](Audio.GeneratorInstance.Setup-ctor.md) | Create a new generator setup. |
