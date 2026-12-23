---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider.ConsumeSampleFramesNativeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider.ConsumeSampleFramesNativeFunction.html"
source_sha256: bbbb0258d9cc092a485aa5295df69bf357797ac1a0f6ec6661564cfe02767a1b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).ConsumeSampleFramesNativeFunction

## Declaration

```csharp
public delegate uint ConsumeSampleFramesNativeFunction(uint providerId,
IntPtr interleavedSampleFrames,
uint sampleFrameCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providerId | Id of the provider. See [AudioSampleProvider.id](Experimental.Audio.AudioSampleProvider-id.md). |
| interleavedSampleFrames | Pointer to the sample frames buffer to fill. The actual C type is float\*. |
| sampleFrameCount | Number of sample frames that can be written into interleavedSampleFrames. |

### Description

Type that represents the native function pointer for consuming sample frames.

Importing a hypothetical native setup function would be done this way:

```csharp
[DllImport(pluginName, ExactSpelling = true, CallingConvention = CallingConvention.Cdecl)]
private static extern void SetConsumeSampleFramesFunction(
    AudioSampleProvider.ConsumeSampleFramesNativeFunction cb, uint id, ushort channelCount, uint sampleRate);
```

See [AudioSampleProvider.consumeSampleFramesNativeFunction](Experimental.Audio.AudioSampleProvider-consumeSampleFramesNativeFunction.md) for how to invoke this native plug-in function.
