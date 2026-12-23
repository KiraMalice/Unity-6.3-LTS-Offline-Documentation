---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioFormat.html"
source_sha256: 48a13d3c4fd9a67cc6317f1cb9144db856350dfdf875282cd102c17b7168e2b6
---

# AudioFormat

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

Represents an audio format containing information used for signal processing.

An [AudioFormat](Audio.AudioFormat.md) provides information such as sample rate, speaker setup,
and buffer size. It is used by types such as [ControlContext](Audio.ControlContext.md) and [ProcessorInstance](Audio.ProcessorInstance.md).
  
  
Additional resources: [AudioConfiguration](AudioConfiguration.md)

### Properties

| Property | Description |
| --- | --- |
| [bufferFrameCount](Audio.AudioFormat-bufferFrameCount.md) | The number of audio frames processed in each audio callback. |
| [channelCount](Audio.AudioFormat-channelCount.md) | The number of channels represented by the current speakerMode. |
| [sampleRate](Audio.AudioFormat-sampleRate.md) | The sample rate this AudioFormat is configured to run at. |
| [speakerMode](Audio.AudioFormat-speakerMode.md) | The speaker mode this AudioFormat is configured to run in. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AudioFormat](Audio.AudioFormat-ctor.md) | Initializes a new instance of AudioFormat using the provided AudioConfiguration. |
