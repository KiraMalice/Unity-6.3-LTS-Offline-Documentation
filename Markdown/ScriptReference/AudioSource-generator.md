---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-generator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-generator.html"
source_sha256: 0aa5e21269b1f9f39c9755658fd2aa9289fad18341684ffa52fd1534fc9807c2
---

# [AudioSource](AudioSource.md).generator

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public Audio.IAudioGenerator generator;
```

### Description

The default [IAudioGenerator](Audio.IAudioGenerator.md) to play next.

When you call [AudioSource.Play](AudioSource.Play.md), the [AudioSource](AudioSource.md) will instantiate a Generator from the IAudioGenerator.CreateRuntime function and render samples from it as the audio system mixes. The instantiated Generator instance will be assigned to [AudioSource.generatorInstance](AudioSource-generatorInstance.md) for runtime scripting control while it is playing.
