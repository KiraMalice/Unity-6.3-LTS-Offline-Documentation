---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-consumeSampleFramesNativeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-consumeSampleFramesNativeFunction.html"
source_sha256: 8cc2740e28293ed413dd9636556c155dee6faa8394303811e19296792ec27b39
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).consumeSampleFramesNativeFunction

## Declaration

```csharp
public static Experimental.Audio.AudioSampleProvider.ConsumeSampleFramesNativeFunction consumeSampleFramesNativeFunction;
```

### Description

Pointer to the native function that provides access to audio sample frames.

This function pointer can be passed to native plug-ins that need to consume sample frames while avoiding any overhead related to going from native to C# or garbage collection interference.  
  
Importing a native function that uses this type, for passing the native function pointer to the native plugin, would look like this:

```csharp
SetConsumeSampleFramesFunction(
    AudioSampleProvider.consumeSampleFramesNativeFunction, signalProvider.id,
    signalProvider.channelCount, signalProvider.sampleRate);
```

See [ConsumeSampleFramesNativeFunction](Experimental.Audio.AudioSampleProvider.ConsumeSampleFramesNativeFunction.md) for how to import a native function that uses this signature.
